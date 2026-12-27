"""CPU-only inference for the pinned Gama FastConformer/RNNT checkpoint."""
import hashlib
import os
import re
from pathlib import Path
import tarfile

import torch
from torch.nn import functional as F
import sentencepiece

MODEL = Path(os.environ.get("VARTHA_DATA", Path(__file__).resolve().parents[2])) / "models/weights/gama/indic-streaming-stt.nemo"
SHA256 = "1f0949f560f3e14b80b77fa0f483aa480ef23abecc198508b73e337fdad84eb0"


class Gama:
    def __init__(self):
        torch.set_num_threads(4)
        with MODEL.open("rb") as src:
            if hashlib.file_digest(src, "sha256").hexdigest() != SHA256:
                raise ValueError("Invalid Gama checkpoint")
            src.seek(0)
            with tarfile.open(fileobj=src, mode="r:") as archive:
                token = next(m for m in archive if m.name.endswith("_tokenizer.model"))
                self.tokenizer = sentencepiece.SentencePieceProcessor(
                    model_proto=archive.extractfile(token).read())
                self.w = torch.load(archive.extractfile("./model_weights.ckpt"),
                                    weights_only=True, map_location="cpu")
        self.blank = self.tokenizer.get_piece_size()
        if self.blank != self.w["joint.joint_net.2.bias"].numel() - 1:
            raise ValueError("Unexpected vocabulary")

    def linear(self, x, name):
        return F.linear(x, self.w[name+".weight"], self.w.get(name+".bias"))

    def norm(self, x, name):
        return F.layer_norm(x, (1024,), self.w[name+".weight"], self.w[name+".bias"])

    def features(self, samples):
        x = torch.from_numpy(samples)
        x = torch.cat((x[:1], x[1:] - 0.97*x[:-1]))
        spec = torch.stft(x, 512, 160, 400, self.w["preprocessor.featurizer.window"],
                          return_complex=True).abs().square()
        mel = torch.log(self.w["preprocessor.featurizer.fb"] @ spec + 2**-24)
        mel = mel[:, :, :len(x)//160]
        x = mel.transpose(1, 2).unsqueeze(1)
        for i in (0, 2, 3, 5, 6):
            name = f"encoder.pre_encode.conv.{i}"
            stride = 2 if i in (0, 2, 5) else 1
            if stride == 2:
                x = F.pad(x, (2, 1, 2, 1))
            x = F.conv2d(x, self.w[name+".weight"], self.w[name+".bias"],
                         stride=stride, groups=256 if i in (2, 5) else 1)
            if i in (0, 3, 6):
                x = F.relu(x)
        return self.linear(x.transpose(1, 2).flatten(2)[0], "encoder.pre_encode.out")

    def encode(self, x):
        n = len(x)
        # Relative positional encoding, 8 heads, 14-frame chunks and 56 left frames.
        ticks = torch.arange(n)
        offsets = ticks[None, :] - ticks[:, None] + n - 1
        chunks = ticks // 14
        delta = chunks[:, None] - chunks[None, :]
        mask = (delta < 0) | (delta > 4)
        phase = torch.arange(n-1, -n, -1)[:, None] * (10000.0 ** (-torch.arange(512)/512))
        position = torch.stack((phase.sin(), phase.cos()), dim=-1).flatten(1)
        for i in range(24):
            layer = f"encoder.layers.{i}."
            def ff(x, suffix):
                name = "feed_forward"+suffix
                y = self.norm(x, layer+"norm_"+name)
                y = F.silu(self.linear(y, layer+name+".linear1"))
                return x + 0.5*self.linear(y, layer+name+".linear2")

            x = ff(x, "1")
            a = layer+"self_attn."
            y = self.norm(x, layer+"norm_self_att")
            q, k, v = [self.linear(y, a+"linear_"+key).view(n, 8, 128) for key in "qkv"]
            p = self.linear(position, a+"linear_pos").view(-1, 8, 128)
            ac = torch.einsum("thd,shd->hts", q+self.w[a+"pos_bias_u"], k)
            bd = torch.einsum("thd,shd->hts", q+self.w[a+"pos_bias_v"], p)
            scores = (ac + bd.gather(2, offsets.expand(8, -1, -1))) / (128**0.5)
            probs = scores.masked_fill(mask, -torch.inf).softmax(-1)
            attended = torch.einsum("hts,shd->thd", probs, v).reshape(n, 1024)
            x = x + self.linear(attended, a+"linear_out")
            c = layer+"conv."
            y = self.norm(x, layer+"norm_conv").T.unsqueeze(0)
            y = F.glu(F.conv1d(y, self.w[c+"pointwise_conv1.weight"]), dim=1)
            y = F.conv1d(F.pad(y, (8, 0)), self.w[c+"depthwise_conv.weight"], groups=1024)
            y = F.silu(self.norm(y[0].T, c+"batch_norm"))
            x = x + F.linear(y, self.w[c+"pointwise_conv2.weight"][:, :, 0])
            x = self.norm(ff(x, "2"), layer+"norm_out")
        return x

    def predict(self, token, state):
        x = self.w["decoder.prediction.embed.weight"][token]
        if token == self.blank:
            x = torch.zeros_like(x)
        next_state = []
        for i, (hidden, cell) in enumerate(state):
            prefix = "decoder.prediction.dec_rnn.lstm."
            def project(t, kind):
                key = kind+"_l"+str(i)
                return F.linear(t, self.w[prefix+"weight_"+key], self.w[prefix+"bias_"+key])
            a, b, c, d = (project(x, "ih")+project(hidden, "hh")).chunk(4)
            cell = b.sigmoid()*cell + a.sigmoid()*c.tanh()
            x = d.sigmoid()*cell.tanh()
            next_state.append((x, cell))
        return self.linear(x, "joint.pred"), next_state

    @torch.inference_mode()
    def words(self, samples, lang="ml"):
        x = self.encode(self.features(samples))
        prompt = x.new_zeros((len(x), 128))
        prompt[:, {"ml": 44, "auto": 101, "en": 0}[lang]] = 1
        x = F.relu(self.linear(torch.cat([x, prompt], -1), "prompt_kernel.0"))
        frames = self.linear(self.linear(x, "prompt_kernel.2"), "joint.enc")
        y, state = self.predict(self.blank, [(x.new_zeros(640), x.new_zeros(640))]*2)
        words = []
        for tick, frame in enumerate(frames):
            for _ in range(10):
                logits = self.linear(F.relu(frame+y), "joint.joint_net.2")
                token = int(logits.argmax())
                if token == self.blank:
                    break
                piece = self.tokenizer.id_to_piece(token)
                if not re.fullmatch(r"<[a-z]{2}-[A-Z]{2}>", piece):
                    if piece.startswith("▁") or not words:
                        words.append(["", tick * 0.08, tick * 0.08])
                    words[-1][0] += piece.lstrip("▁")
                    words[-1][2] = tick * 0.08
                y, state = self.predict(token, state)
        return [w for w in words if w[0]]

    def transcribe(self, samples, lang="ml"):
        return " ".join(word for word, _, _ in self.words(samples, lang))

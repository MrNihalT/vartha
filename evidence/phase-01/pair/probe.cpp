// Developer probe. Supply verified model, little-endian mono PCM16 at 16 kHz,
// language, then greedy or beam. Redirect stdout and stderr to private files.
#include <whisper.h>
#include <cstdio>
#include <cstring>
#include <vector>

int main(int argc, char **argv) {
    if (argc != 5) return 1;
    FILE *input = fopen(argv[2], "rb");
    if (!input) return 2;
    std::vector<float> samples;
    int16_t x;
    while (fread(&x, sizeof x, 1, input)) samples.push_back(x / 32768.f);
    if (ferror(input) || samples.empty()) return 3;
    fclose(input);
    auto c = whisper_context_default_params();
    c.use_gpu = c.flash_attn = false;
    auto *ctx = whisper_init_from_file_with_params(argv[1], c);
    if (!ctx) return 4;
    bool beam = !strcmp(argv[4], "beam");
    auto p = whisper_full_default_params(beam ? WHISPER_SAMPLING_BEAM_SEARCH : WHISPER_SAMPLING_GREEDY);
    if (beam) p.beam_search.beam_size = 5;
    else p.greedy.best_of = 1;
    p.n_threads = 4;
    p.language = !strcmp(argv[3], "auto") ? nullptr : argv[3];
    p.translate = p.detect_language = p.no_timestamps = false;
    p.no_context = true;
    p.temperature = p.temperature_inc = 0;
    p.print_progress = p.print_realtime = p.print_timestamps = p.print_special = false;
    if (whisper_full(ctx, p, samples.data(), samples.size())) return 5;
    printf("%s %d\n", whisper_version(), whisper_full_lang_id(ctx));
    for (int i = 0; i < whisper_full_n_segments(ctx); ++i) {
        const char *s = whisper_full_get_segment_text(ctx, i);
        printf("%lld %lld %zu\n", (long long)whisper_full_get_segment_t0(ctx, i),
               (long long)whisper_full_get_segment_t1(ctx, i), strlen(s));
        fwrite(s, 1, strlen(s), stdout);
    }
    whisper_free(ctx);
}

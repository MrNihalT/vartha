use crate::Result;
use serde_json::Value;
use sha2::{Digest, Sha256};
use std::{
    fs::File,
    io::Read,
    path::{Path, PathBuf},
};

#[derive(Debug, Clone)]
pub struct ModelSpec {
    pub id: String,
    pub size_bytes: u64,
    pub sha256: String,
}

pub fn model_spec(id: &str) -> Result<ModelSpec> {
    let registry: Value = serde_json::from_str(include_str!("../../../models/manifest.json"))?;
    let models = registry["models"]
        .as_array()
        .ok_or("invalid bundled model registry")?;
    let entry = models
        .iter()
        .chain(
            registry["experimental_models"]
                .as_array()
                .into_iter()
                .flatten(),
        )
        .find(|model| model["id"].as_str() == Some(id))
        .ok_or("unknown model ID; see --help")?;
    Ok(ModelSpec {
        id: id.into(),
        size_bytes: entry["size_bytes"].as_u64().ok_or("invalid model size")?,
        sha256: entry["sha256"].as_str().ok_or("invalid model hash")?.into(),
    })
}

#[derive(Debug)]
pub struct VerifiedModel {
    pub(crate) path: PathBuf,
    pub spec: ModelSpec,
}

impl VerifiedModel {
    /// Only local files. Check full SHA-256 with an established hash library.
    pub fn open(id: &str, path: &Path) -> Result<Self> {
        let spec = model_spec(id)?;
        let mut file = File::open(path)?;
        if file.metadata()?.len() != spec.size_bytes {
            return Err("model byte count differs from trusted manifest".into());
        }
        let mut hash = Sha256::new();
        let mut buffer = [0u8; 65536];
        loop {
            let count = file.read(&mut buffer)?;
            if count == 0 {
                break;
            }
            hash.update(&buffer[..count]);
        }
        if format!("{:x}", hash.finalize()) != spec.sha256 {
            return Err("model SHA-256 differs from trusted manifest".into());
        }
        Ok(Self {
            path: path.to_path_buf(),
            spec,
        })
    }
}

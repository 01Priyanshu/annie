//! MemoryBackend trait for all storage backends.

use openjarvis_core::{AnnieError, RetrievalResult};
use serde_json::Value;

pub trait MemoryBackend: Send + Sync {
    fn backend_id(&self) -> &str;
    fn store(
        &self,
        content: &str,
        source: &str,
        metadata: Option<&Value>,
    ) -> Result<String, AnnieError>;
    fn retrieve(
        &self,
        query: &str,
        top_k: usize,
    ) -> Result<Vec<RetrievalResult>, AnnieError>;
    fn delete(&self, doc_id: &str) -> Result<bool, AnnieError>;
    fn clear(&self) -> Result<(), AnnieError>;
    fn count(&self) -> Result<usize, AnnieError>;
}

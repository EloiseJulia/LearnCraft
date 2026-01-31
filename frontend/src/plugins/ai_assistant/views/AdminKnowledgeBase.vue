<template>
  <div class="knowledge-base">
    <div class="page-header">
      <h1>Knowledge Base Management</h1>
      <p class="subtitle">
        Upload and manage learning materials for the AI assistant.
      </p>
    </div>

    <div class="content-grid">
      <!-- Upload Section -->
      <section class="card upload-card">
        <div class="card-header">
          <h2>Upload New Material</h2>
        </div>
        <div class="card-body">
          <div class="upload-zone" :class="{ 'has-file': selectedFile }">
            <input
              type="file"
              id="file-upload"
              @change="handleFileUpload"
              accept=".md,.txt"
              class="file-input"
            />
            <label for="file-upload" class="file-label">
              <span v-if="!selectedFile" class="upload-placeholder">
                <span class="icon">📂</span>
                <span>Choose a file</span>
              </span>
              <span v-else class="selected-filename">
                <span class="icon">📄</span>
                {{ selectedFile.name }}
              </span>
              <span class="file-hint">Supported formats: .md, .txt</span>
            </label>
          </div>

          <div class="actions">
            <button
              @click="uploadFile"
              class="btn-primary"
              :disabled="!selectedFile || uploading"
            >
              {{ uploading ? "Uploading..." : "Upload Document" }}
            </button>
          </div>

          <div
            v-if="uploadStatus"
            class="status-message"
            :class="{ error: uploadError, success: !uploadError }"
          >
            {{ uploadStatus }}
          </div>
        </div>
      </section>

      <!-- Documents List -->
      <section class="card list-card">
        <div class="card-header">
          <h2>Uploaded Documents</h2>
          <span class="badge" v-if="documents.length">{{
            documents.length
          }}</span>
        </div>
        <div class="card-body">
          <div v-if="loading" class="loading-state">
            <span>Loading documents...</span>
          </div>

          <ul v-else-if="documents.length > 0" class="document-list">
            <li
              v-for="(doc, index) in documents"
              :key="index"
              class="document-item"
            >
              <div class="doc-icon">📄</div>
              <div class="doc-info">
                <span class="doc-name">{{ doc.filename }}</span>
                <span class="doc-meta">{{ doc.length }} characters</span>
              </div>
            </li>
          </ul>

          <div v-else class="empty-state">
            <p>No documents found.</p>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import http from "@/utils/http";

const selectedFile = ref(null);
const uploading = ref(false);
const uploadStatus = ref("");
const uploadError = ref(false);
const documents = ref([]);
const loading = ref(false);

const handleFileUpload = (event) => {
  if (event.target.files && event.target.files.length > 0) {
    selectedFile.value = event.target.files[0];
    uploadStatus.value = "";
  }
};

const uploadFile = async () => {
  if (!selectedFile.value) return;

  const formData = new FormData();
  formData.append("file", selectedFile.value);

  uploading.value = true;
  uploadStatus.value = "";
  uploadError.value = false;

  try {
    await http.post("/ai_assistant/upload", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    uploadStatus.value = "Upload successful!";
    selectedFile.value = null;
    // Clear input
    const input = document.getElementById("file-upload");
    if (input) input.value = "";

    fetchDocuments();
  } catch (error) {
    console.error(error);
    uploadStatus.value =
      "Upload failed. " + (error.response?.data?.detail || error.message);
    uploadError.value = true;
  } finally {
    uploading.value = false;
  }
};

const fetchDocuments = async () => {
  loading.value = true;
  try {
    const response = await http.get("/ai_assistant/documents");
    documents.value = response.data;
  } catch (error) {
    console.error("Failed to fetch documents", error);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchDocuments();
});
</script>

<style scoped>
.knowledge-base {
  max-width: 1000px;
  margin: 0 auto;
  padding: 2rem;
}

.page-header {
  margin-bottom: 2rem;
  text-align: center;
}

.page-header h1 {
  font-size: 2rem;
  color: var(--text-primary);
  margin-bottom: 0.5rem;
}

.subtitle {
  color: var(--text-secondary);
}

.content-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 2rem;
}

@media (min-width: 768px) {
  .content-grid {
    grid-template-columns: 1fr 1fr;
    align-items: start;
  }
}

.card {
  background: var(--surface-color);
  border-radius: var(--border-radius-xl);
  box-shadow: var(--shadow-md);
  border: 1px solid var(--border-color);
  overflow: hidden;
}

.card-header {
  padding: 1.5rem;
  border-bottom: 1px solid var(--border-color);
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: #f9fafb;
}

.card-header h2 {
  font-size: 1.1rem;
  margin: 0;
  font-weight: 600;
  color: var(--text-primary);
}

.card-body {
  padding: 1.5rem;
}

/* Upload Zone */
.upload-zone {
  position: relative;
  margin-bottom: 1.5rem;
}

.file-input {
  position: absolute;
  width: 0.1px;
  height: 0.1px;
  opacity: 0;
  overflow: hidden;
  z-index: -1;
}

.file-label {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  padding: 2rem;
  border: 2px dashed var(--border-color);
  border-radius: var(--border-radius-lg);
  cursor: pointer;
  background-color: #f9fafb;
  transition: all 0.2s ease;
}

.file-label:hover {
  border-color: var(--primary-color);
  background-color: rgba(99, 102, 241, 0.05);
}

.icon {
  font-size: 1.5rem;
  margin-right: 0.5rem;
}

.upload-placeholder {
  display: flex;
  align-items: center;
  color: var(--text-secondary);
  font-weight: 500;
}

.selected-filename {
  display: flex;
  align-items: center;
  color: var(--primary-color);
  font-weight: 600;
}

.file-hint {
  font-size: 0.8rem;
  color: var(--text-tertiary);
}

.actions {
  display: flex;
  justify-content: flex-end;
}

.btn-primary {
  background-color: var(--primary-color);
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: var(--border-radius-lg);
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-primary:hover:not(:disabled) {
  background-color: var(--primary-hover);
  transform: translateY(-1px);
}

.btn-primary:disabled {
  background-color: var(--text-tertiary);
  cursor: not-allowed;
  opacity: 0.7;
}

.status-message {
  margin-top: 1rem;
  padding: 0.75rem;
  border-radius: var(--border-radius-md);
  font-size: 0.9rem;
  text-align: center;
}

.status-message.success {
  background-color: #ecfdf5;
  color: #047857;
}

.status-message.error {
  background-color: #fef2f2;
  color: #b91c1c;
}

/* Document List */
.badge {
  background-color: var(--primary-color);
  color: white;
  padding: 0.2rem 0.6rem;
  border-radius: 999px;
  font-size: 0.75rem;
  font-weight: 600;
}

.document-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.document-item {
  display: flex;
  align-items: center;
  padding: 0.75rem;
  background-color: #f9fafb;
  border-radius: var(--border-radius-md);
  border: 1px solid transparent;
  transition: all 0.2s ease;
}

.document-item:hover {
  background-color: white;
  border-color: var(--border-color);
  box-shadow: var(--shadow-sm);
}

.doc-icon {
  font-size: 1.25rem;
  margin-right: 1rem;
}

.doc-info {
  display: flex;
  flex-direction: column;
}

.doc-name {
  font-weight: 500;
  color: var(--text-primary);
  font-size: 0.95rem;
}

.doc-meta {
  font-size: 0.8rem;
  color: var(--text-tertiary);
}

.empty-state {
  text-align: center;
  padding: 2rem 0;
  color: var(--text-secondary);
}

.loading-state {
  text-align: center;
  padding: 2rem 0;
  color: var(--text-secondary);
}
</style>

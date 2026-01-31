<template>
  <div class="ai-assistant">
    <div class="header-row">
      <h1>AI Intelligent Assistant</h1>
      <router-link
        v-if="authStore.user?.is_admin"
        to="/admin/ai-knowledge"
        class="admin-link"
        >Manage Knowledge Base</router-link
      >
    </div>
    <div class="chat-container">
      <div
        v-for="(msg, index) in messages"
        :key="index"
        :class="['message', msg.role]"
      >
        <div class="bubble">
          {{ msg.content }}
        </div>
      </div>
    </div>
    <div class="input-area">
      <input
        v-model="newMessage"
        @keyup.enter="sendMessage"
        placeholder="Ask something about learning materials..."
        :disabled="loading"
      />
      <button @click="sendMessage" :disabled="loading || !newMessage.trim()">
        Send
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import http from "@/utils/http";
import { useAuthStore } from "@/stores/auth";

const authStore = useAuthStore();
const messages = ref([
  {
    role: "assistant",
    content:
      "Hello! I am your AI learning assistant. How can I help you today?",
  },
]);
const newMessage = ref("");
const loading = ref(false);

const sendMessage = async () => {
  if (!newMessage.value.trim()) return;

  const userMsg = newMessage.value;
  messages.value.push({ role: "user", content: userMsg });
  newMessage.value = "";
  loading.value = true;

  try {
    const response = await http.post("/ai_assistant/chat", {
      message: userMsg,
    });
    messages.value.push({ role: "assistant", content: response.data.response });
  } catch (error) {
    console.error("Chat error:", error);
    messages.value.push({
      role: "assistant",
      content: "Sorry, something went wrong. Please try again later.",
    });
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.ai-assistant {
  max-width: 900px;
  margin: 0 auto;
  padding: 1rem;
  height: calc(100vh - 80px); /* Adjust based on header height */
  display: flex;
  flex-direction: column;
}

.header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

h1 {
  font-size: 1.75rem;
  margin: 0;
  background: linear-gradient(
    135deg,
    var(--primary-color),
    var(--primary-hover)
  );
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.admin-link {
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--primary-color);
  text-decoration: none;
  border: 1px solid var(--primary-color);
  padding: 0.5rem 1rem;
  border-radius: var(--border-radius-md);
  transition: all 0.2s ease;
}

.admin-link:hover {
  background-color: rgba(99, 102, 241, 0.05); /* Tint of primary */
}

.chat-container {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
  background-color: var(--surface-color);
  border-radius: var(--border-radius-xl);
  box-shadow: var(--shadow-md);
  margin-bottom: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  border: 1px solid var(--border-color);
}

.message {
  display: flex;
  width: 100%;
}

.message.user {
  justify-content: flex-end;
}

.message.assistant {
  justify-content: flex-start;
}

.bubble {
  max-width: 75%;
  padding: 1rem 1.25rem;
  border-radius: 1.25rem;
  line-height: 1.6;
  font-size: 0.95rem;
  position: relative;
  box-shadow: var(--shadow-sm);
}

.user .bubble {
  background-color: var(--primary-color);
  color: white;
  border-bottom-right-radius: 0.25rem;
}

.assistant .bubble {
  background-color: #f3f4f6;
  color: var(--text-primary);
  border-bottom-left-radius: 0.25rem;
}

/* Input Area */
.input-area {
  display: flex;
  gap: 1rem;
  background-color: var(--surface-color);
  padding: 1rem;
  border-radius: var(--border-radius-xl);
  box-shadow: var(--shadow-lg);
  border: 1px solid var(--border-color);
}

input {
  flex: 1;
  padding: 0.875rem 1rem;
  border: 1px solid var(--border-color);
  border-radius: var(--border-radius-lg);
  font-size: 1rem;
  background-color: #f9fafb;
  transition: all 0.2s ease;
  outline: none;
}

input:focus {
  background-color: white;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
}

button {
  padding: 0 1.5rem;
  height: auto;
  background-color: var(--primary-color);
  color: white;
  border: none;
  border-radius: var(--border-radius-lg);
  cursor: pointer;
  font-weight: 600;
  transition: all 0.2s ease;
}

button:hover:not(:disabled) {
  background-color: var(--primary-hover);
  transform: translateY(-1px);
}

button:disabled {
  background-color: var(--text-tertiary);
  cursor: not-allowed;
}
</style>

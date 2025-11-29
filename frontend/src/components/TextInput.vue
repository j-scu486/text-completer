
<script setup lang="ts">
import { debounce } from '@/helpers/debounce';
import { ref, watch } from 'vue';
import { useSuggestions } from '@/composables/useSuggestions';
import SuggestionBox from './SuggestionBox.vue';

const message = ref('');

const { getCompletions, saveCompletion } = useSuggestions()

watch(message, debounce((newValue: string) => {
  getCompletions(newValue);
}, 500));

const completeMessage = (completion: string) => {
  saveCompletion(completion, message.value);
  message.value = completion;
}

</script>

<template>
  <div class="container">
    <h2>Word Suggester</h2>
    <div class="form-group">
      <label>Type a word</label>
      <textarea v-model="message" placeholder="Type a word"></textarea>
    </div>
    <SuggestionBox :emit-completion="completeMessage" />
  </div>
</template>

<style scoped>
.container {
  max-width: 500px;
  margin: 0 auto;
}

.form-group {
  margin-bottom: 15px;
}

label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
}

input, textarea {
  width: 100%;
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 4px;
  box-sizing: border-box;
}

textarea {
  min-height: 100px;
  resize: vertical;
}

button {
  background-color: #4CAF50;
  color: white;
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  background-color: #45a049;
}

.output {
  margin-top: 20px;
  padding: 15px;
  background-color: #f0f0f0;
  border-radius: 4px;
}
</style>

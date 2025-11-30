<script setup lang="ts">
import { useSuggestions } from '@/composables/useSuggestions';

defineProps<{
  emitCompletion: (completion: string) => void;
}>()

const { suggestions, loading } = useSuggestions();

</script>

<template>
  <div class="container">
    <h3>Suggestion(s)</h3>
    <div v-for="(suggestion, index) in suggestions" :key="index">
      <div class="suggestion" @click="emitCompletion(suggestion)">
        {{ suggestion }}
      </div>
    </div>
    <div class="spinner-container">
      <div class="spinner" v-if="loading"></div>
    </div>
  </div>
</template>

<style scoped>
.spinner-container {
  display: flex;
  justify-content: center;
}
.spinner {
  width: 30px;
  height: 30px;
  border: 5px solid #f3f3f3;
  border-top: 5px solid #6DC3BB;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% {
    transform: rotate(0deg);
  }

  100% {
    transform: rotate(360deg);
  }
}

.suggestion {
  display: inline-block;
  cursor: pointer;
  margin: 10px;
  background-color: white;
  padding: 10px;
  border-radius: 10px;

  &:hover {
    color: #6DC3BB;
    transition: color 0.25s;
  }
}
</style>

<script setup lang="ts">
import { useSuggestions } from '@/composables/useSuggestions';

defineProps<{
  emitCompletion: (completion: string) => void;
}>()

const { suggestions } = useSuggestions();

</script>

<template>
  <div class="container">
    <h3>Suggestion(s)</h3>
    <div v-for="(suggestion, index) in suggestions" :key="index">
      <div class="suggestion" @click="emitCompletion(suggestion)">
        {{ suggestion }}
      </div>
    </div>
  </div>
</template>

<style scoped>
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

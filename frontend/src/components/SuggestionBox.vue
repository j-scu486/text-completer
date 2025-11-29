<script setup lang="ts">
import { useSuggestions } from '@/composables/useSuggestions';

defineProps<{
  emitCompletion: (completion: string) => void;
}>()

const { suggestions } = useSuggestions();

</script>

<template>
  <div>
    <h1>Suggestion(s)</h1>
    <div v-for="(suggestion, index) in suggestions" :key="index">
      <div class="suggestion" @click="emitCompletion(suggestion)">
        {{ suggestion }}
      </div>
    </div>
  </div>
</template>

<style scoped>
.suggestion {
  cursor: pointer;
  margin: 10px 0;
}
</style>

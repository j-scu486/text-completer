<script setup lang="ts">
import { debounce } from '@/helpers/debounce';
import { ref, watch } from 'vue';
import { useSuggestions } from '@/composables/useSuggestions';
import SuggestionBox from './SuggestionBox.vue';
import { useErrors } from '@/composables/useErrors';

const message = ref('');

const { getCompletions, saveCompletion } = useSuggestions()
const { errors } = useErrors();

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
    <h2>Word and Sentence Suggestor</h2>
    <div class="form-group">
      <div class="field">
        <textarea v-model="message" type="text" placeholder="Start typing..." />
      </div>
      <div class="error" v-for="(error, index) in errors" :key="index">
        {{ error }}
      </div>
    </div>
    <SuggestionBox :emit-completion="completeMessage" />
  </div>
</template>

<style scoped lang="scss">
h2 {
  text-align: center;
}

.container {
  max-width: 500px;
  margin: 0 auto;
}

.form-group {
  margin-bottom: 15px;
  text-align: center;
}

.error {
  background-color: rgb(245, 109, 109);
  color: #fff;
  padding: 10px;
  border-radius: 10px;
  display: inline-block;
  margin: 10px 0;
}

label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
}

.field textarea {
  width: 100%;
  padding: 14px;
  border-radius: 10px;
  border: 1px solid #d4d7e1;
  font-size: 16px;
  outline: none;
  transition: border .2s;

  &:focus {
    border-color: #6DC3BB;
  }
}

.output {
  margin-top: 20px;
  padding: 15px;
  background-color: #f0f0f0;
  border-radius: 4px;
}
</style>

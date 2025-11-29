<script setup lang="ts">
import TextInput from './components/TextInput.vue';

</script>

<template>
  <div class="app-container">
    <TextInput />
  </div>
</template>

<style>
body {
  font-family: 'Inter', sans-serif;
  background: #f5f6fa;
  display: flex;
  justify-content: center;
  padding: 60px;
}

h2,
h3 {
  color: #393D7E;
  text-align: center;
}

h2 {
  margin: 0 0 24px;
  font-size: 22px;
  font-weight: 600;
}

.app-container {
  width: 800px;
}
</style>

<script setup>
import { ref, onMounted, watch } from 'vue'

const models = ['GPT-4', 'Claude', 'Gemini']
const selectedModel = ref('')

onMounted(() => {
  const savedModel = localStorage.getItem('selectedModel')
  if (savedModel && models.includes(savedModel)) {
    selectedModel.value = savedModel
  } else {
    selectedModel.value = models[0]
  }
})

watch(selectedModel, (newModel) => {
  localStorage.setItem('selectedModel', newModel)
})
</script>

<template>
  <div class="model-selector">
    <label for="model-select">Select Model:</label>
    <select id="model-select" v-model="selectedModel">
      <option v-for="model in models" :key="model" :value="model">
        {{ model }}
      </option>
    </select>
  </div>
</template>

<style scoped>
.model-selector {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px;
  border-radius: 8px;
  background-color: #f7f7f7;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

label {
  font-weight: bold;
  color: #333;
}

select {
  padding: 8px 12px;
  border-radius: 6px;
  border: 1px solid #ccc;
  background-color: white;
  font-size: 1em;
  cursor: pointer;
  transition: border-color 0.2s;
}

select:hover {
  border-color: #007bff;
}

select:focus {
  outline: none;
  border-color: #007bff;
  box-shadow: 0 0 0 2px rgba(0, 123, 255, 0.25);
}
</style>

import { ref } from 'vue'

const COMPLETION_URL = "http://localhost:8000/completions";

type Response = {
  prefix: string;
  suggestions: string[];
};

const suggestions = ref<string[]>([])

export function useSuggestions() {

  const getCompletions = async (text: string) => {
    if (text.length === 0) {
      suggestions.value = [];
      return;
    }

    const result = await fetch(`${COMPLETION_URL}?text=${text}`);

    if (!result.ok) {
      throw new Error("not ok result");
    }

    const data: Response = await result.json();
    suggestions.value = data.suggestions;
  }

  const saveCompletion = async (completion: string, text: string) => {
    const result = await fetch(COMPLETION_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ completion, text }),
    });

    if (!result.ok) {
      throw new Error("Could not save completion");
    }
  }

  return { getCompletions, saveCompletion, suggestions }
}

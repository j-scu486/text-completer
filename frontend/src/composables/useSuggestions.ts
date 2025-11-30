import { ref } from 'vue'
import { useErrors, type ErrorResponse } from './useErrors';

const COMPLETION_URL = "http://localhost:8000/completions";

type Response = {
  prefix: string;
  suggestions: string[];
};

const suggestions = ref<string[]>([])

export function useSuggestions() {
  const { updateErrors, clearErrors } = useErrors();

  const getCompletions = async (text: string) => {
    if (text.length === 0) {
      suggestions.value = [];
      clearErrors();

      return;
    }

    const result = await fetch(`${COMPLETION_URL}?text=${text}`);

    if (!result.ok) {
      const data: ErrorResponse = await result.json();
      updateErrors(data);

      return;
    }

    const data: Response = await result.json();
    suggestions.value = data.suggestions;
    clearErrors();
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
      const data: ErrorResponse = await result.json();
      updateErrors(data);

      return;
    }

    clearErrors();
  }

  return { getCompletions, saveCompletion, suggestions }
}

import { ref } from "vue";

export type ErrorResponse = {
  detail: ErrorDetail[];
}

type ErrorDetail = {
  input: string,
  msg: string,
  type: string,
}

enum ErrorTypes {
  STRING_TOO_LONG = "string_too_long",
  STRING_PATTERN_MISMATCH = "string_pattern_mismatch",
  VALIDATION_ERROR = "validationError",
}

const errors = ref<string[]>([]);

export function useErrors() {
  const updateErrors = (errorResponse: ErrorResponse) => {
    errors.value = errorResponse.detail.map(error => {
      switch (error.type) {
        case ErrorTypes.STRING_TOO_LONG:
          return "Input is too long";
        case ErrorTypes.STRING_PATTERN_MISMATCH:
          return "Please enter valid text (letters and basic punctuation only)";
        case ErrorTypes.VALIDATION_ERROR:
          return "Invalid input provided";
        default:
          return error.msg || "An error occurred";
      }
    });

    console.log(errors.value);
  }

  const clearErrors = () => {
    errors.value = [];
  }

  return { errors, updateErrors, clearErrors }
}

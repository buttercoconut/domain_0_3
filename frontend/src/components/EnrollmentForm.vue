<template>
  <div>
    <h1>Student Enrollment</h1>
    <form @submit.prevent="enroll">
      <label>Student ID: <input v-model="studentId" type="number" required /></label>
      <label>Course ID: <input v-model="courseId" type="number" required /></label>
      <button type="submit">Enroll</button>
    </form>
    <p v-if="message">{{ message }}</p>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import axios from 'axios'

const studentId = ref(1)
const courseId = ref(1)
const message = ref('')

async function enroll() {
  try {
    const res = await axios.post(`http://localhost:8000/students/${studentId.value}/enroll`, {
      course_id: courseId.value
    })
    message.value = `Enrolled in ${res.data.enrolled_courses}`
  } catch (e: any) {
    message.value = e.response?.data?.detail || 'Error'
  }
}
</script>

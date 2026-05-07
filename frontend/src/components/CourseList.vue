<template>
  <div>
    <h1>Course List</h1>
    <ul>
      <li v-for="course in courses" :key="course.id">
        {{ course.title }} ({{ course.enrolled }}/{{ course.capacity }})
      </li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

interface Course {
  id: number
  title: string
  capacity: number
  enrolled: number
}

const courses = ref<Course[]>([])

onMounted(async () => {
  const res = await axios.get('http://localhost:8000/courses/')
  courses.value = res.data
})
</script>

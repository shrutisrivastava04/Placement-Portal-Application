<template>
    <div class="page">
        <h1> My Applications </h1>

        <div v-if="applications.length === 0"> 
            <p>No applications yet.</p>
        </div>

        <div v-for="app in applications" :key="app.application_id" class="card">
            <h2>{{ app.job_title }}</h2>

            <p><strong>Company:</strong>{{ app.company }}</p>
            <p><strong>Status:</strong>{{ app.status }}</p>
            <p><strong>Applied On:</strong>{{ app.applied_on }}</p>

            <p v-if="app.interview_date">
                <strong>Interview:</strong> {{ app.interview_date }}
            </p>

            <p v-if="app.feedback">
                <strong>Feedback:</strong> {{ app.feedback }}
            </p>
        </div>
    </div>
</template>

<script setup>

import { ref, onMounted } from "vue";
import api from "../../services/api";

const applications = ref([])

async function loadApplications() {
    try{
        const response = await api.get("/student/applications")
        applications.value = response.data;
    }
    catch (err){
        console.error(err)
    }
}

onMounted(loadApplications);

</script>

<style scoped>

.page{
    padding:40px;
    background: #f5f7fb;
    min-height: 100vh;
}

.card{
    background: white;
    margin-top:20px;
    padding: 20px;
    border-radius:10px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

</style>

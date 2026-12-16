<template>
    <div class="page">

        <div class="top-bar">

            <h1>My Jobs</h1>
            <router-link to="/company/jobs/create">
                <button>Create Job</button>
            </router-link>

        </div>

        <table v-if="jobs.length">
            <thead>
                <tr>
                    <th>Title</th>
                    <th>Openings</th>
                    <th>Minimum CGPA</th>
                    <th>Location</th>
                    <th>Type</th>
                    <th>Salary</th>
                    <th>Status</th>
                    <th width="250">Actions</th>
                </tr>
            </thead>

            <tbody>
                <tr v-for="job in jobs" :key="job.id">

                    <td>{{ job.job_title }}</td>
                    <td>{{ job.openings }}</td>
                    <td>{{ job.min_cgpa }}</td>
                    <td>{{ job.location }}</td>
                    <td>{{ job.job_type }}</td>
                    <td>{{ job.salary || "-" }}</td>
                    <td>{{ job.status }}</td>

                    <td>
                        <button class="view" @click="viewApplicants(job.id)">
                            Applicants
                        </button>

                        <button class="close" @click="closeJob(job.id)" :disabled="job.status==='closed'">
                            Close
                        </button>
                    </td>
                </tr>
            </tbody>
        </table>

        <p v-else>No jobs posted yet.</p>
    </div>
</template>

<script setup>

import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import api from "../../services/api";

const router = useRouter()
const jobs = ref([])

async function loadJobs() {
    const response = await api.get("/company/jobs")
    jobs.value = response.data
}

async function closeJob(id){
    if(!confirm("Close this job?")) return
    await api.put(`/company/job/${id}/close`)
    loadJobs()
}

function viewApplicants(id){
    router.push(`/company/job/${id}/applications`)
}

onMounted(loadJobs)
</script>

<style scoped>

.page{
    padding:30px;
}

.top-bar{
    display: flex;
    justify-content: space-between;
    align-items:center;
    margin-bottom:25px;
}

h1{
    color: #620686;
}

table{
    width:100%;
    border-collapse:collapse;
}

th, td{
    border:1px solid #ddd;
    padding:12px;
    text-align: center;
}

th{
    background: #620686;
    color:white;
}

button{
    padding:9px 14px;
    border: none;
    border-radius: 6px;
    color: white;
    cursor: pointer;
    margin-right: 8px;
}

.top-bar button{
    background: #620686;
}

.view{
    background: #3498db;
}

.close{
    background: #d32f2f;
}

button:disabled{
    background: gray;
    cursor: not-allowed;
}

a{
    text-decoration: none;
}

</style>

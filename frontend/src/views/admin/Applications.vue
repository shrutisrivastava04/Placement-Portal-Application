<template>
    <div class="page">
        <div class="top-bar">
            <h1>Application Management</h1>
            <button @click="loadApplications">
                Refresh
            </button>
        </div>    

        <table v-if="applications.length">
            <thead>
                <tr>
                    <th>Student</th>
                    <th>Company</th>
                    <th>Job</th>
                    <th>Status</th>
                    <th>Applied On</th>
                    <th width="150">Actions</th>
                </tr>
            </thead>

            <tbody>
                <tr 
                    v-for="application in applications"
                    :key="application.id">

                    <td>{{ application.student_name }}</td>
                    <td>{{ application.company }}</td>
                    <td>{{ application.job_title }}</td>
                    <td>{{ application.status }}</td>
                    <td>{{ application.application_date }}</td>

                    <td>
                        <button class="view" @click="viewApplication(application.id)">
                            View
                        </button>
                    </td>
            
                </tr>
            </tbody>
        </table>
    
        <p v-else>No applications found.</p>

        <InfoModal 
            :show="showApplication"
            title="Application Details"
            @close="showApplication=false">

            <div v-if="selectedApplication">
                <div class="details">

                    <p><strong>Student</strong></p>
                    <p>{{  selectedApplication.student_name }}</p>

                    <p><strong>Roll Number</strong></p>
                    <p>{{  selectedApplication.roll_no }}</p>

                    <p><strong>Branch</strong></p>
                    <p>{{  selectedApplication.branch }}</p>

                    <p><strong>Company</strong></p>
                    <p>{{  selectedApplication.company }}</p>

                    <p><strong>Job Title</strong></p>
                    <p>{{  selectedApplication.job_title }}</p>

                    <p><strong>Status</strong></p>
                    <p>{{  selectedApplication.status }}</p>

                    <p><strong>Applied On</strong></p>
                    <p>{{  selectedApplication.application_date }}</p>

                    <p><strong>Interview Date</strong></p>
                    <p>{{  selectedApplication.interview_date || "-" }}</p>

                </div>

                <hr>
            
                <div class="feedback">
                    <h3>Feedback</h3>
                    <p>{{ selectedApplication.feedback || "No feedback available." }}</p>
                </div>

                <hr>
                <div class="resume">
                    <h3>Resume</h3>
                    <div v-if="selectedApplication.resume">
                        <a :href="selectedApplication.resume" target="_blank">
                            View Resume
                        </a>
                    </div>

                    <p v-else>
                        Resume not uploaded.
                    </p>
                </div>
            </div>
        </InfoModal>
    </div>
</template>

<script setup>

import { ref, onMounted } from "vue";
import api from "../../services/api";
import InfoModal from "../../components/InfoModal.vue"

const applications = ref([]);
const selectedApplication = ref(null);
const showApplication = ref(false);

async function loadApplications(){
    const response = await api.get("/admin/applications");
    applications.value = response.data;
}

function viewApplication(id){
    selectedApplication.value=applications.value.find(application => application.id === id);
    showApplication.value=true;
}

onMounted(loadApplications);
</script>

<style scoped>

.page{
    padding:30px;
}

.top-bar{
    display:flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

h1{
    color:#620686;
}

table{
    width:100%;
    border-collapse:collapse;
}

th,td{
    border:1px solid #ddd;
    padding: 12px;
    text-align: center;
}

th{
    background: #620686;
    color: white;
}

button{
    padding: 8px 14px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    color: white;
}

.view{
    background: #3498db;
}

.details{
    display: grid;
    grid-template-columns: 180px 1fr;
    row-gap:14px;
    column-gap:20px;
}

.details p{
    margin:0;
}

hr{
    margin:25px 0;
    border:none;
    border-top:1px solid #ddd;
}

.feedback h3, .resume h3{
    margin-top: 0;
    color:#620686;
}

.feedback p{
    line-height: 1.7;
    white-space: pre-wrap;
}

.resume a{
    color:#3498db;
    font-weight: bold;
    text-decoration: none;
}

.resume a:hover{
    text-decoration: underline;
}

</style>

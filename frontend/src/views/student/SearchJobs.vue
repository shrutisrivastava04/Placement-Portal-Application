<template>
    <div class="page">
        <h2> Search Jobs </h2>

        <div class="search-bar">
            <input v-model="keyword" placeholder="Search by company, skill, location or title"
            @keyup.enter="searchJobs">

            <button @click="searchJobs">
                Search
            </button>
        </div>

        <table v-if="jobs.length">
            <thead>
                <tr>
                    <th>Company</th>
                    <th>Title</th>
                    <th>Location</th>
                    <th>Type</th>
                    <th>Skills</th>
                    <th>Deadline</th>
                    <th></th>
                </tr>
            </thead>


            <tbody>
                <tr v-for="job in jobs" :key="job.id">
                
                    <td>{{ job.company }}</td>
                    <td>{{ job.job_title }}</td>
                    <td>{{ job.location }}</td>
                    <td>{{ job.job_type }}</td>
                    <td>{{ job.skills_required }}</td>
                    <td>{{ job.deadline }}</td>

                    <td>
                        <button @click="apply(job.id)">
                            Apply
                        </button>
                    </td>
                </tr>
            </tbody>
        </table>

        <p v-if="!jobs.length && message">
            {{ message }}
        </p>

    </div>
</template>

<script setup>

import {ref} from "vue"
import api from "../../services/api"

const keyword=ref("")
const jobs=ref([])
const message=ref("")

async function searchJobs() {
    if(!keyword.value){
        message.value="Enter a keyword."
        return
    }

    try{
        const response = await api.get("/jobs/search", {
            params:{
                q:keyword.value
            }
        })

        jobs.value=response.data

        if (jobs.value.length === 0) {
            message.value = "No matching jobs found."
        } else {
        message.value=""
        }
    }
    catch(error){
        if (error.response){
            message.value=error.response.data.message
        }
        else{
            message.value="Server not reachable."
        }
    }
}

async function apply(id) {
    try {
        const response = await api.post(`/jobs/${id}/apply`)
        alert(response.data.message)
    }
    catch(error){
        alert(error.response?.data.message || "Failed")
    }
}

</script>

<style scoped>

.page{
    padding:30px;
}

h2{
    margin: 0;
    color: #6b00b3;
    font-size:34px;
}

.search-bar{
    display:flex;
    gap:10px;
    margin-bottom: 20px;
    font-size:21px;
}

input{
    flex:1;
    padding:12px;
}

button{
    margin-top:15px;
    padding: 12px;
    border: none;
    border-radius: 8px;
    background: #6b00b3;
    color: white;
    cursor: pointer;
    display: flex;
    font-size:24px;
}

button:hover{
    background: #54008d;
}

table{
    width: 100%;
    border-collapse: collapse;
}

th,td{
    border:1px solid #ddd;
    padding:12px;
}

th{
    background:#620686;
    color:white;
}

</style>

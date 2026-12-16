<template>
    <div class="page">
        <h2> Placement Confirmation </h2>

        <table v-if="placements.length">
            <thead>
                <tr>
                    <th>Company</th>
                    <th>Job</th>
                    <th>Salary</th>
                    <th>Joining Date</th>
                    <th>Placed On</th>
                </tr>
            </thead>

            <tbody>
                <tr 
                v-for="placement in placements"
                :key="placement.company">

                <td>{{ placement.company }}</td>
                <td>{{ placement.job_title }}</td>
                <td>{{ placement.salary || "-" }}</td>
                <td>{{ placement.joining_date || "-" }}</td>
                <td>{{ placement.placed_on }}</td>
            
                </tr>
            </tbody>
        </table>

        <p>{{ message }}</p>
    </div>
</template>

<script setup>

import {ref, onMounted} from "vue";
import api from "../../services/api";

const placements=ref([])
const message=ref("")

onMounted(loadPlacements)

async function loadPlacements() {
    try{
        const response = await api.get("/student/placements")
        placements.value = response.data

        if (!placements.value.length){
            message.value="No placement record found."
        }
    } catch (error) {
        message.value=error.response?.data.message || "Unable to load."
    }
}

</script>

<style scoped>

.page{
    padding:30px;
}

table{
    width: 100%;
    border-collapse: collapse;
}

th, td{
    border:1px solid #ddd;
    padding:12px;
}

th{
    background:#620686;
    color:white;
}

</style>

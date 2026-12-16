<template>
    <div class="page">

        <h2> Export Application History </h2>
        <p> Generate a CSV of all your applications. </p>

        <button @click="exportCSV">
            Export CSV
        </button>

        <p>{{ message }}</p>

    </div>

</template>

<script setup>

import {ref} from "vue";
import api from "../../services/api";

const message=ref("")

async function exportCSV() {
    try {
        const response = await api.post("/student/export")
        message.value = response.data.message
    } catch (error) {
        message.value=error.response?.data.message || "Failed."
    }
}

</script>

<style scoped>

.page{
    padding:30px;
}

button{
    padding:15px 30 px;
    background: #620686;
    color: white;
    border: none;
    cursor: pointer;
    border-radius: 8px;
}

</style>

<template>
    <div class="page">

        <div class="top">

            <h1> Company Management </h1>

            <input v-model="keyword" placeholder="Search company by name, industry or location..." 
            @keyup.enter="searchCompanies" />

            <button @click="searchCompanies">
                Search
            </button>

            <button @click="loadCompanies">
                Refresh
            </button>

        </div>

        <table v-if="companies.length">
            <thead>
                <tr>
                    <th>Company</th>
                    <th>Email</th>
                    <th>Industry</th>
                    <th>Location</th>
                    <th>Approval</th>
                    <th>Status</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="company in companies" :key="company.id">
                    
                    <td>{{ company.company_name }}</td>
                    <td>{{ company.email }}</td>
                    <td>{{ company.industry }}</td>
                    <td>{{ company.location }}</td>
                    <td>{{ company.approval_status }}</td>
                    <td>{{ company.status }}</td>

                    <td> 
                        <button class="approve" @click="approve(company.id)" :disabled="company.approval_status === 'Approved'">
                            Approve
                        </button>

                        <button class="blacklist" @click="blacklist(company.id)">
                            Blacklist
                        </button>

                        <button class="deactivate" @click="deactivate(company.id)">
                            Deactivate
                        </button>

                        <button class="delete" @click="removeCompany(company.id)">
                            Delete
                        </button>

                    </td>

                </tr>
            </tbody>
        </table>

        <p v-else>No companies found.</p>
    
    </div>

</template>

<script setup>

import { ref, onMounted } from "vue";
import api from "../../services/api";

const companies = ref([])
const keyword = ref("")

async function loadCompanies(){
    try{
        const response = await api.get("/admin/companies")
        companies.value = response.data
    } catch (error) {
        console.log(error)
    }
}

async function searchCompanies(){
    if (!keyword.value) {
        loadCompanies()
        return
    }

    try{
        const response = await api.get("/admin/companies/search", {
            params:{
                q:keyword.value
            }
        })
        companies.value = response.data
    }

    catch(error){
        console.log(error)
    }
}

async function approve(id) {
    await api.put(`/admin/company/${id}/approve`)
    loadCompanies()
}

async function blacklist(id) {
    await api.put(`/admin/company/${id}/blacklist`)
    loadCompanies()
}

async function deactivate(id) {
    await api.put(`/admin/company/${id}/deactivate`)
    loadCompanies()
}

async function removeCompany(id) {
    if (confirm("Delete this company?")){
        await api.delete(`/admin/company/${id}`)
        loadCompanies()
    }
}

onMounted(loadCompanies)

</script>

<style scoped>

.page{
    padding:40px;
}

.top{
    display:flex;
    gap:15px;
    margin-bottom:25px;
    align-items:center;
}

h1{
    color:#620686;
}

input{
    width:280px;
    padding:10px;
}

table{
    width:100%;
    border-collapse: collapse;
}

th, td{
    border:1px solid #ddd;
    padding:12px;
    text-align:center;
}

th{
    background:#620686;
    color:white;
}

button{
    margin:3px;
    padding:8px 12px;
    border:none;
    border-radius:6px;
    cursor:pointer;
    color:white;
    background:#620686
}

.approve{
    background: #2e7d32;
}

.blacklist{
    background: #000000;
}

.deactivate{
    background:#c62828;
}

button:hover{
    opacity:.9;
}

</style>

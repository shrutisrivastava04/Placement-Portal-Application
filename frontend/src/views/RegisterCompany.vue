<template>
    <div class="register-page">
        <div class="register-card">
            <h2>Company Registration</h2>

            <input v-model="form.username" placeholder="Username" />
            <input v-model="form.email" type="email" placeholder="Email" />
            <input v-model="form.password" type="password" placeholder="Password" />

            <input v-model="form.company_name" placeholder="Company Name" />
            <input v-model="form.industry" placeholder="Industry" />
            <input v-model="form.location" placeholder="Location" />

            <textarea v-model="form.description" placeholder="Company Description"></textarea>
            
            <button @click="registerCompany">
                Register Company
            </button>

            <p class="message">{{ message }}</p>

            <router-link to="/login">
                Already have an account? Login.
            </router-link>
        </div>
    </div>

</template>

<script setup>

import { reactive, ref } from "vue";
import { useRouter } from 'vue-router';
import api from "../services/api";

const router = useRouter();
const message = ref("");
const form = reactive({
    username: "",
    email: "",
    password: "",
    company_name: "",
    industry: "",
    location: "",
    description: ""
});

async function registerCompany() {
    try {
        const response = await api.post("/register/company", form);
        message.value = response.data.message;
        setTimeout(() => {router.push("/login");}, 1500);
    } catch (error) {
        if (error.response) {
            message.value = error.response.data.message;
        } else {
            message.value = "Server not reachable.";
        }
    }
}
</script>

<style scoped>

.register-page{
    display:flex;
    justify-content: center;
    align-items:center;
    min-height: 100vh;
    background: #f5f7fb;
}

.register-card{
    width:450px;
    background: white;
    padding:40px;
    border-radius: 15px;
    box-shadow: 0 5px 20px rgba(0,0,0,.15);
}

.register-card h2{
    margin-bottom: 25px;
}

input, textarea{
    width: 100%;
    margin-bottom: 16px;
    padding:12px;
    border-radius: 8px;
    border: 1px solid #ccc;
    box-sizing:border-box;
    font-size: 15px;
}

textarea{
    resize:none;
    height:100px
}

button{
    width: 100%;
    padding: 14px;
    border: none;
    border-radius: 8px;
    background: #ca162e;
    color:white;
    font-size: 17px;
    cursor: pointer;
}

button:hover{
    background:#b0042c;
}

.message{
    text-align: center;
    margin-top: 18px;
    color:green;
}


a{
    display:block;
    text-align:center;
    margin-top:15px;
}

</style>

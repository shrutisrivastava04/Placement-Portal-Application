import { createRouter, createWebHistory } from "vue-router";
import LoginView from "../views/LoginView.vue";
import RegisterStudent from "../views/RegisterStudent.vue";
import RegisterCompany from "../views/RegisterCompany.vue";

import AdminDashboard from "../views/admin/Dashboard.vue";
import Companies from "../views/admin/Companies.vue";
import Students from "../views/admin/Students.vue";
import Jobs from "../views/admin/Jobs.vue";
import Applications from "../views/admin/Applications.vue";

import CompanyDashboard from "../views/company/Dashboard.vue";
import CompanyJobs from "../views/company/Jobs.vue";
import CreateJob from "../views/company/CreateJob.vue";
import Applicants from "../views/company/Applicants.vue";

import StudentDashboard from "../views/student/Dashboard.vue";
import StudentJobs from "../views/student/Jobs.vue";
import MyApplications from "../views/student/MyApplications.vue";
import SearchJobs from "../views/student/SearchJobs.vue";
import Profile from "../views/student/Profile.vue";
import PlacementConfirmation from "../views/student/PlacementConfirmation.vue";
import ExportApplications from "../views/student/ExportApplications.vue";

const routes = [
    {
        path: "/",
        redirect: "/login"
    },

    {
        path:"/login",
        component: LoginView
    },

    {
        path:"/admin",
        component: AdminDashboard
    },

    {
        path:"/admin/companies",
        component: Companies
    },

    {
        path:"/admin/students",
        component: Students
    },

    {
        path:"/admin/jobs",
        component: Jobs
    },

    {
        path:"/admin/applications",
        component: Applications
    },

    {
        path:"/company",
        component: CompanyDashboard
    },

    {
        path: "/company/jobs",
        component: CompanyJobs
    },


    {
        path:"/company/jobs/create",
        component: CreateJob
    },

    {
        path:"/company/job/:id/applications",
        component: Applicants
    },

    {
        path:"/student",
        component: StudentDashboard
    },

    {
        path:"/register/student",
        component: RegisterStudent,
    },

    {
        path:"/register/company",
        component: RegisterCompany
    },

    {
        path:"/student/jobs",
        component: StudentJobs
    },

    {
        path:"/student/applications",
        component: MyApplications
    },

    {
        path:"/student/search",
        component: SearchJobs
    },

    {
        path:"/student/profile",
        component: Profile
    },

    {
        path:"/student/placements",
        component: PlacementConfirmation
    },

    {
        path:"/student/export",
        component: ExportApplications
    }

];

const router = createRouter({
    history: createWebHistory(),
    routes
});

export default router;

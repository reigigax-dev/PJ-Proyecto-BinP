import { useContext } from "react";
// Funciones
import { AuthContext } from "@/services/auth/auth-context";
import { Navigate, Outlet } from "react-router";
import { MainNavbar } from "@/layouts/navbar";
import { MainTabs } from "@/layouts/tabs";
import { MainSidebar } from "@/layouts/sidebar";

export const IndexBase = () => {
    const { user, loading } = useContext(AuthContext)!;

    if (loading) return null;
    if (!user) return <Navigate to="/" replace />;

    return (
        <div className="flex min-h-screen flex-col bg-primary">
            <MainNavbar />
            <div className="mx-auto w-full max-w-container flex-1 px-4 py-8 md:px-8">
                <Outlet />
            </div>
            <MainSidebar />
            <MainTabs />
        </div>
    )
};

import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router";
import { RouteProvider } from "@/providers/router-provider";
import { ThemeProvider } from "@/providers/theme-provider";
import "@/styles/globals.css";
// Funciones
import { AuthProvider } from "./services/auth/auth-provider";
// Paginas
import { HomeScreen } from "@/pages/home-screen";
import { NotFound } from "@/pages/not-found";
import { Login } from "@/pages/login";

createRoot(document.getElementById("root")!).render(
    <StrictMode>
        <AuthProvider>
            <ThemeProvider>
                <BrowserRouter>
                    <RouteProvider>
                        <Routes>
                            <Route path="/" element={<Login />} />
                            <Route path="/home" element={<HomeScreen />} />
                            <Route path="*" element={<NotFound />} />
                        </Routes>
                    </RouteProvider>
                </BrowserRouter>
            </ThemeProvider>
        </AuthProvider>
    </StrictMode>,
);

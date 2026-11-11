import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router";
import { RouteProvider } from "@/providers/router-provider";
import { ThemeProvider } from "@/providers/theme-provider";
import "@/styles/globals.css";
// Funciones
import { AuthProvider } from "./services/auth/auth-provider";
// Pagina Base
import { IndexBase } from "./layouts/base";
// Paginas de Autenticacion [NO REQUIERE DE SESION]
import { Login } from "@/pages/auth/login";
//import { Singup } from "@/pages/auth/singup";
//import { PasswordRecover } from "@/pages/auth/pass-reset";
// Paginas principales      [REQUIERE SESION]
import { Home } from "@/pages/home";
import { Loan } from "@/pages/loan";
import { Profile } from "@/pages/profile";
import { Inventory } from "@/pages/inventory";
// Paginas de error
import { NotFound } from "@/pages/error/not-found";



createRoot(document.getElementById("root")!).render(
    <StrictMode>
        <AuthProvider>
            <ThemeProvider>
                <BrowserRouter>
                    <RouteProvider>
                        <Routes>
                            <Route path="/" element={<Login />} />
                            <Route element={<IndexBase />}>
                                <Route path="/home" element={<Home />} />
                                <Route path="/inventory" element={<Inventory />} />
                                <Route path="/loan" element={<Loan />} />
                                <Route path="/profile" element={<Profile />} />
                            </Route>
                            <Route path="*" element={<NotFound />} />
                        </Routes>
                    </RouteProvider>
                </BrowserRouter>
            </ThemeProvider>
        </AuthProvider>
    </StrictMode>,
);

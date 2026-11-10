import { useState, useEffect, type PropsWithChildren } from "react";
import { AuthContext, type User } from "./auth-context";

const API = 'http://127.0.0.1:8000/api/v1';

const clearLocalStorageTokens = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('refresh');
}

const isTokenValid = async (token: string) => {
    const response = await fetch(`${API}/auth/token/validate/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ token })
    });
    return response.ok;
}

const refreshSessionToken = async (): Promise<string | null> => {
    const refresh = localStorage.getItem('refresh');
    if (!refresh) return null;

    const response = await fetch(`${API}/auth/token/refresh/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ refresh }),
    });

    const data = await response.json();
    localStorage.setItem('token', data.access);
    return data.access;
}

const fetchUser = async (email_or_id: string): Promise <User | null> => {
    const response = await fetch(`${API}/my/user/info/${email_or_id}`);
    return response.ok ? response.json() : null;
}

const fetchUserFromToken = async (token: string): Promise<User | null> => {
    const response = await fetch(`${API}/auth/token/decoder/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ token }),
    });
    if (!response) return null;
    const payload = await response.json();
    return fetchUser(payload.user_id);
}

export const AuthProvider = ({ children }: PropsWithChildren) => {
    const [user, setUser] = useState<User | null>(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const initialize = async () => {
            try {
                let token = localStorage.getItem('token');
                if (token) {
                    const userData = await fetchUserFromToken(token);
                    if (userData) {
                        setUser(userData);
                    } else {
                        clearLocalStorageTokens();
                    }
                } else {
                    clearLocalStorageTokens();
                }
            } catch (error) {
                console.error("Error al restaurar la sesion", error);
                clearLocalStorageTokens();
            } finally {
                setLoading(false);
            }
        }
        initialize();
    }, []);

    const login = async (email: string, password: string) => {
        try {
            const response = await fetch(`${API}/auth/token/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, password })
            });
            if (!response) return false;

            const data = await response.json();
            localStorage.setItem('token', data.access);
            localStorage.setItem('refresh', data.refresh);

            const userData = await fetchUser(email);
            setUser(userData);
            return userData !== null;
        } catch (error) {
            console.error('Login fallido', error);
            return false
        }
    }

    const logout = () => {
        clearLocalStorageTokens();
        setUser(null);
    }

    return (
        <AuthContext.Provider value={{user, loading, login, logout}}>
            {children}
        </AuthContext.Provider>
    )
}
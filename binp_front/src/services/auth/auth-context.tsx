import { createContext } from "react";

export const ApiEndpoint = 'http://127.0.0.1:8000/api/v1';

export interface User {
    email: string,
    first_names: string,
    last_names: string,
    is_active: boolean,
    configuration: string,
    last_login: string,
}

export const AuthContext =  createContext<{
    user: User | null;
    loading: boolean;
    login: (username: string, password: string) => Promise<boolean>;
    logout: () => void;
} | null>(null);

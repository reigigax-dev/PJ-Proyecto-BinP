// Endpoints
export const MainApiEndpoint = "http://127.0.0.1:8000/api/v1/my/user/info"
export const DecoderApiEndpoint = "http://127.0.0.1:8000/api/v1/auth/token/decoder"

// Funciones
export const formatDate = (value: string) => {
    const date = new Date(value);
    return isNaN(date.getTime()) ? value : date.toLocaleDateString("es-CL");
};

// Esquemas

interface GroupsInterface {
    id: number;
    user_id: number;
    group_id: number;
}

interface PermissionsInterface {
    id: number;
    user_id: number;
    permission_id: number;
}

export interface UserInterface {
    email: string;
    first_names: string;
    last_names: string;
    groups: GroupsInterface[];
    user_permissions: PermissionsInterface[];
    is_staff: boolean;
    is_active: boolean;
    configuration: string;
    last_login: string;
    date_joined: string;
}
import axios from "axios";

const API = "http://127.0.0.1:8000/auth";

export const loginUser = async (data) => {
    const response = await axios.post(
        `${API}/login`,
        data
    );

    return response.data;
};

export const registerUser = async (data) => {
    const response = await axios.post(
        `${API}/register`,
        data
    );

    return response.data;
};
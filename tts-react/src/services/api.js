import axios from "axios";

const API_BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    console.log(`API Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    console.error("API Error:", error);
    return Promise.reject(error);
  }
);

export { API_BASE_URL };

// API 函数
export const createOrder = async (orderData) => {
  try {
    const response = await api.post("/api/create-order", orderData);
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "创建请求失败");
  }
};

export const generateAudio = async (orderId) => {
  try {
    const response = await api.post("/api/generate-audio", { orderId });
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "生成音频失败");
  }
};

export const getAudio = async (orderId) => {
  try {
    const response = await api.get("/api/get-audio", {
      params: { orderId },
    });
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "获取音频失败");
  }
};

export const initDatabase = async () => {
  try {
    const response = await api.get("/api/init-db");
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "数据库初始化失败");
  }
};

export default api;

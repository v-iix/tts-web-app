import axios from "axios";
import { CONFIG } from "../config";

const api = axios.create({
  baseURL: CONFIG.API_BASE_URL,
  timeout: 120000, // 生成语音时长可能较长，设置120秒超时
});

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    return config;
  },
  (error) => {
    return Promise.reject(error);
  },
);

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    return Promise.reject(error);
  },
);

// API 函数

export const getAvailableVoices = async () => {
  try {
    const response = await api.get("/api/available-voices");
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "获取语音类型失败！");
  }
};

export const createOrder = async (orderData) => {
  try {
    const response = await api.post("/api/create-order", orderData);
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "创建请求失败！");
  }
};

export const generateAudio = async (orderId) => {
  try {
    const response = await api.post("/api/generate-audio", { orderId });
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "生成音频失败！");
  }
};

export const getAudio = async (orderId) => {
  try {
    const response = await api.get("/api/get-audio", {
      params: { orderId },
    });
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "获取音频失败！");
  }
};

// todo: 初始化数据库
export const initDatabase = async () => {
  try {
    const response = await api.get("/api/init-db");
    return response;
  } catch (error) {
    throw new Error(error.response?.data?.message || "数据库初始化失败！");
  }
};

export default api;

// 应用配置
export const CONFIG = {
  API_BASE_URL: process.env.REACT_APP_API_URL || "http://localhost:8000",
  PRICE_PER_CHAR: 0.1,
  MINIMUM_COST: 1.0,
  PAYMENT_CHECK_INTERVAL: 3000, // 3秒
  MAX_TEXT_LENGTH: 10000,
};

export default CONFIG;

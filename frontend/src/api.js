import axios from 'axios';
const API_BASE = process.env.REACT_APP_API_BASE || 'http://localhost:8000/api';
export async function getAffiliates() { return axios.get(API_BASE + '/affiliates/'); }
export async function validateCoupon(code) { return axios.post(API_BASE + '/coupons/validate_coupon/', { code }); }

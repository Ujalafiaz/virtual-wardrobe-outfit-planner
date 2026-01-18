import { Platform } from 'react-native';

// --- Centralized API Configuration ---
// Use your machine's local IP address.
// To find it, run 'ipconfig' (Windows) or 'ifconfig' (macOS/Linux) in your terminal.
const IP_ADDRESS = '10.211.0.106'; // <-- This is your computer's current IP address
const PORT = 5000;

const API_URL = Platform.OS === 'web'
  ? `http://localhost:${PORT}`
  : `http://${IP_ADDRESS}:${PORT}`;
  

export default API_URL;



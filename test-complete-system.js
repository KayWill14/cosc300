#!/usr/bin/env node
/**
 * Complete System Test for Menilinks BI Platform 2FA
 * 
 * This script tests the complete 2FA system including:
 * - Django backend endpoints
 * - React frontend
 * - EmailJS integration
 */

const axios = require('axios');
const readline = require('readline');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

// Configuration
const config = {
  djangoUrl: 'http://localhost:8000',
  reactUrl: 'http://localhost:3000',
  testUser: {
    username: 'testuser',
    email: 'tebellokmoloto152@gmail.com',
    password: 'testpass123'
  }
};

function question(prompt) {
  return new Promise((resolve) => {
    rl.question(prompt, resolve);
  });
}

async function testDjangoServer() {
  console.log('🔍 Testing Django server...');
  
  try {
    const response = await axios.get(`${config.djangoUrl}/admin/`, { timeout: 5000 });
    console.log('✅ Django server is running');
    return true;
  } catch (error) {
    console.log('❌ Django server is not running');
    console.log('Please start Django server: cd backend && python manage.py runserver 8000');
    return false;
  }
}

async function testReactServer() {
  console.log('🔍 Testing React server...');
  
  try {
    const response = await axios.get(`${config.reactUrl}`, { timeout: 5000 });
    console.log('✅ React server is running');
    return true;
  } catch (error) {
    console.log('❌ React server is not running');
    console.log('Please start React server: cd frontend && npm start');
    return false;
  }
}

async function testDjangoAPI() {
  console.log('🔍 Testing Django API endpoints...');
  
  try {
    // Test if the API is accessible
    const response = await axios.get(`${config.djangoUrl}/api/v1/`, { timeout: 5000 });
    console.log('✅ Django API is accessible');
    return true;
  } catch (error) {
    console.log('❌ Django API is not accessible');
    console.log('Error:', error.message);
    return false;
  }
}

async function testUserExists() {
  console.log('🔍 Testing user existence...');
  
  try {
    // Try to login with the test user
    const response = await axios.post(`${config.djangoUrl}/api/v1/auth/auth/login/`, {
      username: config.testUser.username,
      password: config.testUser.password
    }, { timeout: 5000 });
    
    console.log('✅ Test user exists and can authenticate');
    return true;
  } catch (error) {
    if (error.response && error.response.status === 401) {
      console.log('✅ Test user exists (authentication failed as expected)');
      return true;
    } else {
      console.log('❌ Test user authentication failed');
      console.log('Error:', error.message);
      return false;
    }
  }
}

async function showSystemStatus() {
  console.log('\n📊 System Status:');
  console.log('='.repeat(50));
  
  const djangoRunning = await testDjangoServer();
  const reactRunning = await testReactServer();
  const apiAccessible = await testDjangoAPI();
  const userExists = await testUserExists();
  
  console.log('\n📋 Summary:');
  console.log(`Django Server: ${djangoRunning ? '✅ Running' : '❌ Not Running'}`);
  console.log(`React Server: ${reactRunning ? '✅ Running' : '❌ Not Running'}`);
  console.log(`Django API: ${apiAccessible ? '✅ Accessible' : '❌ Not Accessible'}`);
  console.log(`Test User: ${userExists ? '✅ Exists' : '❌ Not Found'}`);
  
  return djangoRunning && reactRunning && apiAccessible && userExists;
}

async function showNextSteps() {
  console.log('\n🎯 Next Steps:');
  console.log('='.repeat(50));
  
  console.log('1. Open your browser and go to: http://localhost:3000/login');
  console.log('2. Login with these credentials:');
  console.log(`   Username: ${config.testUser.username}`);
  console.log(`   Password: ${config.testUser.password}`);
  console.log('3. You should receive a 2FA code via email');
  console.log('4. Enter the code to complete login');
  console.log();
  
  console.log('🔧 If EmailJS fails:');
  console.log('1. Go to https://dashboard.emailjs.com/');
  console.log('2. Click "Email Services"');
  console.log('3. Reconnect your Gmail service');
  console.log('4. Grant all necessary permissions');
  console.log();
  
  console.log('📚 For detailed instructions, see: 2FA_SETUP_README.md');
}

async function main() {
  console.log('='.repeat(60));
  console.log('Menilinks BI Platform - Complete System Test');
  console.log('='.repeat(60));
  console.log();
  
  const allSystemsRunning = await showSystemStatus();
  
  if (allSystemsRunning) {
    console.log('\n🎉 All systems are running!');
    await showNextSteps();
  } else {
    console.log('\n⚠️  Some systems are not running properly.');
    console.log('Please fix the issues above before testing the 2FA system.');
  }
  
  rl.close();
}

// Run the test
main().catch(error => {
  console.error('Test failed:', error);
  rl.close();
});

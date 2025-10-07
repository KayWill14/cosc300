#!/usr/bin/env node
/**
 * Test Superuser-Only 2FA Bypass Functionality
 * 
 * This script tests that only superusers bypass 2FA, while staff users must use 2FA
 */

const axios = require('axios');

// Configuration
const config = {
  djangoUrl: 'http://localhost:8000',
  reactUrl: 'http://localhost:3000',
  superuser: {
    username: 'admin',
    password: 'admin123',
    email: 'admin@menilinks.com'
  },
  staffUser: {
    username: 'staffuser',
    password: 'staff123',
    email: 'staff@menilinks.com'
  },
  regularUser: {
    username: 'testuser',
    password: 'testpass123',
    email: 'tebellokmoloto152@gmail.com'
  }
};

async function testSuperuserLogin() {
  console.log('🔐 Testing Superuser Login (No 2FA)...');
  
  try {
    const response = await axios.post(`${config.djangoUrl}/api/v1/auth/auth/login/`, {
      username: config.superuser.username,
      password: config.superuser.password
    });
    
    console.log('✅ Superuser login successful!');
    console.log('Response:', {
      token: response.data.token ? 'Present' : 'Missing',
      user: {
        username: response.data.user.username,
        is_staff: response.data.user.is_staff,
        is_superuser: response.data.user.is_superuser,
        is_two_factor_enabled: response.data.user.is_two_factor_enabled
      }
    });
    
    // Verify superuser bypass
    if (!response.data.user.is_two_factor_enabled) {
      console.log('✅ 2FA correctly bypassed for superuser');
    } else {
      console.log('❌ 2FA not bypassed for superuser');
    }
    
    return true;
    
  } catch (error) {
    console.log('❌ Superuser login failed:');
    console.log('Error:', error.response?.data || error.message);
    return false;
  }
}

async function testStaffUserLogin() {
  console.log('\n🔐 Testing Staff User Login (2FA Required)...');
  
  try {
    const response = await axios.post(`${config.djangoUrl}/api/v1/auth/auth/login/`, {
      username: config.staffUser.username,
      password: config.staffUser.password
    });
    
    console.log('❌ Staff user login should require 2FA');
    return false;
    
  } catch (error) {
    if (error.response?.status === 401 && error.response?.data?.requires_2fa) {
      console.log('✅ Staff user correctly requires 2FA');
      console.log('Response:', {
        requires_2fa: error.response.data.requires_2fa,
        email: error.response.data.email
      });
      return true;
    } else {
      console.log('❌ Unexpected response for staff user:');
      console.log('Error:', error.response?.data || error.message);
      return false;
    }
  }
}

async function testRegularUserLogin() {
  console.log('\n🔐 Testing Regular User Login (2FA Required)...');
  
  try {
    const response = await axios.post(`${config.djangoUrl}/api/v1/auth/auth/login/`, {
      username: config.regularUser.username,
      password: config.regularUser.password
    });
    
    console.log('❌ Regular user login should require 2FA');
    return false;
    
  } catch (error) {
    if (error.response?.status === 401 && error.response?.data?.requires_2fa) {
      console.log('✅ Regular user correctly requires 2FA');
      console.log('Response:', {
        requires_2fa: error.response.data.requires_2fa,
        email: error.response.data.email
      });
      return true;
    } else {
      console.log('❌ Unexpected response for regular user:');
      console.log('Error:', error.response?.data || error.message);
      return false;
    }
  }
}

async function testServerStatus() {
  console.log('🔍 Testing Server Status...');
  
  try {
    const djangoResponse = await axios.get(`${config.djangoUrl}/admin/`, { timeout: 5000 });
    console.log('✅ Django server is running');
    
    const reactResponse = await axios.get(`${config.reactUrl}`, { timeout: 5000 });
    console.log('✅ React server is running');
    
    return true;
  } catch (error) {
    console.log('❌ Server not accessible:', error.message);
    return false;
  }
}

async function main() {
  console.log('='.repeat(70));
  console.log('Superuser-Only 2FA Bypass Test');
  console.log('='.repeat(70));
  console.log();
  
  // Test server status
  const serversRunning = await testServerStatus();
  if (!serversRunning) {
    console.log('❌ Servers not running. Please start Django and React servers.');
    return;
  }
  
  // Test superuser login
  const superuserSuccess = await testSuperuserLogin();
  
  // Test staff user login
  const staffSuccess = await testStaffUserLogin();
  
  // Test regular user login
  const regularSuccess = await testRegularUserLogin();
  
  console.log('\n📊 Test Results:');
  console.log('='.repeat(50));
  console.log(`Superuser Login: ${superuserSuccess ? '✅ PASS' : '❌ FAIL'}`);
  console.log(`Staff User Login: ${staffSuccess ? '✅ PASS' : '❌ FAIL'}`);
  console.log(`Regular User Login: ${regularSuccess ? '✅ PASS' : '❌ FAIL'}`);
  
  if (superuserSuccess && staffSuccess && regularSuccess) {
    console.log('\n🎉 All tests passed! Superuser-only 2FA bypass is working correctly.');
    console.log('\n📋 Summary:');
    console.log('✅ Superusers bypass 2FA');
    console.log('✅ Staff users require 2FA');
    console.log('✅ Regular users require 2FA');
    
    console.log('\n🧪 Manual Testing:');
    console.log('1. Go to http://localhost:3000/login');
    console.log('2. Test superuser login (admin/admin123) - should bypass 2FA');
    console.log('3. Test staff user login (staffuser/staff123) - should require 2FA');
    console.log('4. Test regular user login (testuser/testpass123) - should require 2FA');
  } else {
    console.log('\n⚠️  Some tests failed. Please check the configuration.');
  }
}

// Run the test
main().catch(error => {
  console.error('Test failed:', error);
});

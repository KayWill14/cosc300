const fetch = require('node-fetch');

async function testLoginFlow() {
  console.log('=== TESTING COMPLETE LOGIN FLOW ===\n');
  
  const baseUrl = 'http://localhost:8000/api/v1/auth';
  const credentials = {
    username: 'tebellomoloto16',
    password: 'test123'
  };
  
  try {
    // Step 1: Test login (should return 401 with 2FA required)
    console.log('1. Testing login...');
    const loginResponse = await fetch(`${baseUrl}/auth/login/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(credentials)
    });
    
    const loginData = await loginResponse.json();
    console.log(`   Status: ${loginResponse.status}`);
    console.log(`   Response:`, loginData);
    
    if (loginResponse.status !== 401) {
      console.log('   ❌ Expected 401 status, got', loginResponse.status);
      return;
    }
    
    if (loginData.error !== 'Two-factor authentication required') {
      console.log('   ❌ Expected 2FA required error');
      return;
    }
    
    console.log('   ✅ Login step successful - 2FA required\n');
    
    // Step 2: Send 2FA code
    console.log('2. Sending 2FA code...');
    const testCode = '123456';
    const sendCodeResponse = await fetch(`${baseUrl}/2fa/send-code/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: loginData.email,
        code: testCode
      })
    });
    
    const sendCodeData = await sendCodeResponse.json();
    console.log(`   Status: ${sendCodeResponse.status}`);
    console.log(`   Response:`, sendCodeData);
    
    if (sendCodeResponse.status !== 200) {
      console.log('   ❌ Failed to send 2FA code');
      return;
    }
    
    console.log('   ✅ 2FA code sent successfully\n');
    
    // Step 3: Verify 2FA code
    console.log('3. Verifying 2FA code...');
    const verifyResponse = await fetch(`${baseUrl}/2fa/verify-code/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: credentials.username,
        password: credentials.password,
        two_factor_code: testCode
      })
    });
    
    const verifyData = await verifyResponse.json();
    console.log(`   Status: ${verifyResponse.status}`);
    console.log(`   Response:`, verifyData);
    
    if (verifyResponse.status !== 200) {
      console.log('   ❌ 2FA verification failed');
      return;
    }
    
    if (!verifyData.token) {
      console.log('   ❌ No token received');
      return;
    }
    
    console.log('   ✅ 2FA verification successful - Token received\n');
    console.log('=== LOGIN FLOW COMPLETED SUCCESSFULLY ===');
    console.log('Token:', verifyData.token);
    console.log('User:', verifyData.user);
    
  } catch (error) {
    console.error('❌ Error during login flow:', error.message);
  }
}

// Run the test
testLoginFlow();





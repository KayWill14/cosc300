# 🔐 Admin 2FA Bypass Guide

## ✅ Feature Implemented

Admin users (staff or superuser) can now bypass 2FA authentication and login directly with username and password.

## 🎯 How It Works

### Backend Logic
- **Admin Check**: Users with `is_staff=True` or `is_superuser=True` skip 2FA
- **Login Flow**: Admin users go directly to dashboard after password verification
- **Security**: Admin status is verified on both frontend and backend

### Frontend Logic
- **Admin Detection**: Checks `user.is_staff` or `user.is_superuser`
- **UI Feedback**: Shows "(Admin access)" message on successful login
- **No 2FA Step**: Admin users don't see the 2FA verification screen

## 👤 Test Users Available

### Admin User (No 2FA Required)
- **Username**: `admin`
- **Password**: `admin123`
- **Email**: `admin@menilinks.com`
- **Status**: Superuser + Staff
- **2FA**: Bypassed automatically

### Regular User (2FA Required)
- **Username**: `testuser`
- **Password**: `testpass123`
- **Email**: `tebellokmoloto152@gmail.com`
- **Status**: Regular user
- **2FA**: Required (email verification)

## 🧪 Testing Instructions

### Test Admin Login (No 2FA)
1. Go to: **http://localhost:3000/login**
2. Enter credentials:
   - Username: `admin`
   - Password: `admin123`
3. Click "Sign In"
4. **Expected**: Direct redirect to dashboard with "(Admin access)" message
5. **No 2FA**: No email verification required

### Test Regular User Login (2FA Required)
1. Go to: **http://localhost:3000/login**
2. Enter credentials:
   - Username: `testuser`
   - Password: `testpass123`
3. Click "Sign In"
4. **Expected**: 2FA verification screen
5. **Email**: Receive 6-digit code via EmailJS
6. **Complete**: Enter code and access dashboard

## 🔧 Creating New Admin Users

### Via Management Command
```bash
cd backend
python manage.py create_user_with_2fa \
  --username admin2 \
  --email admin2@menilinks.com \
  --full-name "Admin User 2" \
  --staff \
  --superuser \
  --enable-2fa
```

**Note**: 2FA will be skipped for admin users with a warning message.

### Via Django Admin
1. Go to: **http://localhost:8000/admin/**
2. Login with admin credentials
3. Navigate to "Users" section
4. Create new user with staff/superuser permissions
5. 2FA will be automatically bypassed

## 🛡️ Security Considerations

### Admin Privileges
- **Staff Users**: Can access admin interface and bypass 2FA
- **Superusers**: Have full system access and bypass 2FA
- **Regular Users**: Must complete 2FA for security

### Best Practices
1. **Limit Admin Users**: Only grant admin privileges to trusted users
2. **Strong Passwords**: Admin accounts should have strong passwords
3. **Monitor Access**: Track admin login activities
4. **Regular Audits**: Review admin user list periodically

## 📊 User Types and 2FA Behavior

| User Type | 2FA Required | Login Flow | Access Level |
|-----------|--------------|------------|--------------|
| **Superuser** | ❌ No | Direct to Dashboard | Full System Access |
| **Staff** | ❌ No | Direct to Dashboard | Admin Interface |
| **Regular User** | ✅ Yes | Username → 2FA → Dashboard | Standard Access |

## 🔍 Code Changes Made

### Backend Changes
- **LoginView**: Added admin check before 2FA verification
- **Verify2FACodeView**: Added admin bypass logic
- **Management Command**: Skip 2FA for admin users

### Frontend Changes
- **Login Component**: Added admin detection and UI feedback
- **Auth Logic**: Handle admin users without 2FA step

## 🚨 Troubleshooting

### Admin User Still Asked for 2FA
1. Check user permissions in Django admin
2. Verify `is_staff` or `is_superuser` is True
3. Clear browser cache and try again

### Regular User Bypasses 2FA
1. Check user permissions (should not be staff/superuser)
2. Verify 2FA settings in Django admin
3. Check MFA settings for the user

### Login Issues
1. Verify user exists in database
2. Check password is correct
3. Ensure user is active (`is_active=True`)

## 📚 API Endpoints

### Admin Login Flow
```
POST /api/v1/auth/auth/login/
{
  "username": "admin",
  "password": "admin123"
}
```

**Response**: Direct success with user data and `is_two_factor_enabled: false`

### Regular User Login Flow
```
POST /api/v1/auth/auth/login/
{
  "username": "testuser",
  "password": "testpass123"
}
```

**Response**: 401 with `requires_2fa: true` and email

## 🎉 Success Indicators

### Admin Login Success
- ✅ Direct redirect to dashboard
- ✅ "(Admin access)" message
- ✅ No 2FA screen
- ✅ Full system access

### Regular User Login Success
- ✅ 2FA verification screen
- ✅ Email verification code
- ✅ Successful login after code entry
- ✅ Standard user access

---

**🎯 Ready to test? Try both admin and regular user logins to see the difference!**

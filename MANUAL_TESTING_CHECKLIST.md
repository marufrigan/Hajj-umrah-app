# Manual Testing Checklist

Use this checklist to manually test all features of the Hajj/Umrah Assistant app.

## Backend API Testing

### Health & Status
- [ ] GET `/health` returns `{"status": "healthy"}`
- [ ] GET `/` returns API information
- [ ] API documentation available at `/docs`

### Authentication
- [ ] POST `/auth/registerAgency` - Register new agency successfully
- [ ] POST `/auth/registerAgency` - Reject duplicate email
- [ ] POST `/auth/registerAgency` - Reject duplicate phone
- [ ] POST `/auth/login` - Login with correct credentials
- [ ] POST `/auth/login` - Reject wrong password
- [ ] POST `/auth/login` - Reject non-existent user

### Agency Management (Requires Auth)
- [ ] POST `/agency/uploadTent` - Upload tent with valid data
- [ ] POST `/agency/uploadTent` - Reject without authentication
- [ ] POST `/agency/uploadHotel` - Upload hotel with valid data
- [ ] GET `/agency/tents` - List all agency tents
- [ ] GET `/agency/hotels` - List all agency hotels
- [ ] GET `/agency/pilgrims` - List assigned pilgrims

### Pilgrim Management
- [ ] POST `/pilgrim/register` - Register new pilgrim
- [ ] POST `/pilgrim/register` - Reject duplicate phone
- [ ] GET `/pilgrim/{id}` - Get pilgrim by ID
- [ ] GET `/pilgrim/phone/{phone}` - Get pilgrim by phone
- [ ] GET `/pilgrim/{id}` - Return 404 for non-existent pilgrim

### Location & Navigation
- [ ] GET `/location/tent/{pilgrim_id}` - Get tent location
- [ ] GET `/location/tent/{pilgrim_id}` - Return 404 if no tent assigned
- [ ] GET `/location/hotel/{pilgrim_id}` - Get hotel location
- [ ] GET `/location/hotel/{pilgrim_id}` - Return 404 if no hotel assigned

### Chatbot
- [ ] POST `/chatbot/message` - Process English message
- [ ] POST `/chatbot/message` - Process Bangla message
- [ ] POST `/chatbot/message` - Process Arabic message
- [ ] POST `/chatbot/message` - Process Urdu message
- [ ] POST `/chatbot/message` - Auto-detect language
- [ ] POST `/chatbot/message` - Classify "find_tent" intent
- [ ] POST `/chatbot/message` - Classify "find_water" intent
- [ ] POST `/chatbot/message` - Classify "emergency" intent
- [ ] POST `/chatbot/message` - Classify "help_ritual" intent

### Alerts
- [ ] GET `/alerts/heat` - Get heat alerts list
- [ ] GET `/alerts/heat?limit=5` - Get limited heat alerts
- [ ] GET `/alerts/crowd` - Get crowd alerts list
- [ ] POST `/alerts/push` - Send test push notification

---

## Flutter Mobile App Testing

### App Launch
- [ ] App launches without errors
- [ ] Splash screen displays correctly
- [ ] App navigates to language selection (first time)
- [ ] App navigates to home (if language already selected)

### Language Selection
- [ ] All 4 languages display correctly
- [ ] Selecting Bangla saves preference
- [ ] Selecting Arabic saves preference
- [ ] Selecting English saves preference
- [ ] Selecting Urdu saves preference
- [ ] App navigates to home after selection

### Home Screen
- [ ] All action cards display correctly
- [ ] "Find My Tent" button works
- [ ] "Find My Hotel" button works
- [ ] "Chatbot" button works
- [ ] "Ritual Guide" button works
- [ ] "Emergency" button works
- [ ] "Navigation" button works
- [ ] Settings icon opens settings screen
- [ ] Safety alerts card displays

### Navigation Screen
- [ ] Google Maps loads correctly
- [ ] Current location marker displays
- [ ] Destination marker displays
- [ ] Navigation button centers on destination
- [ ] Works for tent location
- [ ] Works for hotel location
- [ ] Shows error if pilgrim not registered
- [ ] Shows error if location not found

### Chatbot Screen
- [ ] Chat interface displays correctly
- [ ] Can type and send message
- [ ] Bot responds in correct language
- [ ] Intent classification works
- [ ] Language detection works
- [ ] Multiple messages work correctly
- [ ] Loading indicator shows while processing

### Emergency Screen
- [ ] All emergency buttons display
- [ ] "Call 999" button works
- [ ] "Police" button works
- [ ] "Ambulance" button works
- [ ] "Fire Department" button works
- [ ] Phone dialer opens correctly

### Ritual Guide Screen
- [ ] Hajj rituals list displays
- [ ] Umrah rituals list displays
- [ ] All steps show correctly
- [ ] Scroll works properly

### Settings Screen
- [ ] Current language displays
- [ ] Language selection dialog works
- [ ] Language change persists
- [ ] About section displays

### Push Notifications
- [ ] App requests notification permission
- [ ] FCM token is generated
- [ ] Receives heat alert notifications
- [ ] Receives crowd alert notifications
- [ ] Notification displays correctly
- [ ] Tapping notification opens app

---

## Admin Portal Testing

### Registration & Login
- [ ] Registration form displays
- [ ] Can register new agency
- [ ] Registration validates required fields
- [ ] Login form displays
- [ ] Can login with registered credentials
- [ ] Login rejects wrong password
- [ ] Can toggle between login/register

### Dashboard
- [ ] All tabs display correctly
- [ ] Can switch between tabs
- [ ] Logout button works

### Tents Tab
- [ ] Upload tent form displays
- [ ] Can upload new tent
- [ ] Tent list displays after upload
- [ ] All tent fields save correctly

### Hotels Tab
- [ ] Upload hotel form displays
- [ ] Can upload new hotel
- [ ] Hotel list displays after upload
- [ ] All hotel fields save correctly

### Pilgrims Tab
- [ ] Pilgrims list displays
- [ ] Shows assigned pilgrims correctly
- [ ] Displays pilgrim information correctly

---

## Integration Testing

### Complete Flow 1: Agency Setup
1. [ ] Agency registers via admin portal
2. [ ] Agency logs in
3. [ ] Agency uploads tent location
4. [ ] Agency uploads hotel location
5. [ ] Agency views uploaded locations

### Complete Flow 2: Pilgrim Journey
1. [ ] Pilgrim registers via mobile app
2. [ ] Pilgrim selects language
3. [ ] Pilgrim asks chatbot "Where is my tent?"
4. [ ] Pilgrim uses navigation to tent
5. [ ] Pilgrim receives heat alert
6. [ ] Pilgrim receives crowd alert
7. [ ] Pilgrim uses emergency feature

### Complete Flow 3: Multilingual
1. [ ] Test all features in Bangla
2. [ ] Test all features in Arabic
3. [ ] Test all features in English
4. [ ] Test all features in Urdu
5. [ ] Verify language switching works

---

## Performance Testing

### Backend
- [ ] API response time < 500ms
- [ ] Database queries are optimized
- [ ] Handles 10+ concurrent requests
- [ ] No memory leaks

### Mobile App
- [ ] App starts in < 3 seconds
- [ ] Screen transitions are smooth
- [ ] Maps load in < 5 seconds
- [ ] No lag when typing in chatbot

---

## Security Testing

- [ ] JWT tokens expire correctly
- [ ] Passwords are hashed
- [ ] SQL injection attempts fail
- [ ] CORS is configured correctly
- [ ] Input validation works
- [ ] Unauthorized access is blocked

---

## Error Handling

### Backend
- [ ] Returns proper error codes (400, 401, 404, 500)
- [ ] Error messages are clear
- [ ] Database errors are handled
- [ ] API errors are logged

### Mobile App
- [ ] Network errors show user-friendly message
- [ ] Invalid input shows error
- [ ] App doesn't crash on errors
- [ ] Error recovery works

---

## Notes

- Test on both Android and iOS if possible
- Test with different network conditions
- Test with different screen sizes
- Document any bugs found
- Test edge cases and boundary conditions


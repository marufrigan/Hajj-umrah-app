import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'screens/splash_screen.dart';
import 'screens/language_select_screen.dart';
import 'screens/home_screen.dart';
import 'screens/navigation_screen.dart';
import 'screens/emergency_screen.dart';
import 'screens/ritual_guide_screen.dart';
import 'screens/settings_screen.dart';
import 'screens/chatbot_screen.dart';
import 'providers/language_provider.dart';
import 'providers/pilgrim_provider.dart';
import 'services/api_service.dart';
import 'services/firebase_service.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  
  // Initialize Firebase
  try {
    await Firebase.initializeApp();
    await FirebaseService.initialize();
  } catch (e) {
    print("Firebase initialization error: $e");
  }
  
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => LanguageProvider()),
        ChangeNotifierProvider(create: (_) => PilgrimProvider()),
      ],
      child: Consumer<LanguageProvider>(
        builder: (context, languageProvider, _) {
          return MaterialApp(
            title: 'Hajj/Umrah Assistant',
            debugShowCheckedModeBanner: false,
            theme: ThemeData(
              primarySwatch: Colors.green,
              primaryColor: const Color(0xFF1B5E20),
              scaffoldBackgroundColor: Colors.white,
              fontFamily: 'NotoSans',
            ),
            home: const SplashScreen(),
            routes: {
              '/language': (context) => const LanguageSelectScreen(),
              '/home': (context) => const HomeScreen(),
              '/navigation': (context) => const NavigationScreen(),
              '/emergency': (context) => const EmergencyScreen(),
              '/ritual': (context) => const RitualGuideScreen(),
              '/settings': (context) => const SettingsScreen(),
              '/chatbot': (context) => const ChatbotScreen(),
            },
          );
        },
      ),
    );
  }
}


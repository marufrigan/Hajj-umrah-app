import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../providers/language_provider.dart';

class LanguageSelectScreen extends StatelessWidget {
  const LanguageSelectScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Select Language / ভাষা নির্বাচন করুন'),
        backgroundColor: const Color(0xFF1B5E20),
      ),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(20.0),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const Icon(
                Icons.language,
                size: 80,
                color: Color(0xFF1B5E20),
              ),
              const SizedBox(height: 30),
              const Text(
                'Choose your preferred language',
                style: TextStyle(
                  fontSize: 22,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 10),
              const Text(
                'আপনার পছন্দের ভাষা নির্বাচন করুন',
                style: TextStyle(
                  fontSize: 18,
                  color: Colors.grey,
                ),
              ),
              const SizedBox(height: 40),
              _buildLanguageButton(
                context,
                'বাংলা',
                'Bangla',
                'bn',
                Icons.flag,
              ),
              const SizedBox(height: 15),
              _buildLanguageButton(
                context,
                'العربية',
                'Arabic',
                'ar',
                Icons.flag,
              ),
              const SizedBox(height: 15),
              _buildLanguageButton(
                context,
                'English',
                'English',
                'en',
                Icons.flag,
              ),
              const SizedBox(height: 15),
              _buildLanguageButton(
                context,
                'اردو',
                'Urdu',
                'ur',
                Icons.flag,
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildLanguageButton(
    BuildContext context,
    String nativeName,
    String englishName,
    String code,
    IconData icon,
  ) {
    return SizedBox(
      width: double.infinity,
      height: 60,
      child: ElevatedButton(
        onPressed: () async {
          final languageProvider = Provider.of<LanguageProvider>(context, listen: false);
          languageProvider.setLanguage(code);
          
          final prefs = await SharedPreferences.getInstance();
          await prefs.setString('language', code);
          await prefs.setBool('language_selected', true);
          
          if (context.mounted) {
            Navigator.pushReplacementNamed(context, '/home');
          }
        },
        style: ElevatedButton.styleFrom(
          backgroundColor: const Color(0xFF1B5E20),
          foregroundColor: Colors.white,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(12),
          ),
        ),
        child: Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(icon),
            const SizedBox(width: 15),
            Text(
              '$nativeName ($englishName)',
              style: const TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.w500,
              ),
            ),
          ],
        ),
      ),
    );
  }
}


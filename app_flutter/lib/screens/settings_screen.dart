import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../providers/language_provider.dart';

class SettingsScreen extends StatelessWidget {
  const SettingsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final languageProvider = Provider.of<LanguageProvider>(context);
    
    return Scaffold(
      appBar: AppBar(
        title: const Text('Settings / সেটিংস'),
        backgroundColor: const Color(0xFF1B5E20),
      ),
      body: ListView(
        children: [
          ListTile(
            leading: const Icon(Icons.language),
            title: const Text('Language / ভাষা'),
            subtitle: Text(_getLanguageName(languageProvider.currentLanguage)),
            trailing: const Icon(Icons.arrow_forward_ios),
            onTap: () => _showLanguageDialog(context, languageProvider),
          ),
          const Divider(),
          ListTile(
            leading: const Icon(Icons.info),
            title: const Text('About / সম্পর্কে'),
            subtitle: const Text('App version 1.0.0'),
          ),
        ],
      ),
    );
  }

  void _showLanguageDialog(BuildContext context, LanguageProvider provider) {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Select Language'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            _buildLanguageOption(context, provider, 'bn', 'বাংলা'),
            _buildLanguageOption(context, provider, 'ar', 'العربية'),
            _buildLanguageOption(context, provider, 'en', 'English'),
            _buildLanguageOption(context, provider, 'ur', 'اردو'),
          ],
        ),
      ),
    );
  }

  Widget _buildLanguageOption(
    BuildContext context,
    LanguageProvider provider,
    String code,
    String name,
  ) {
    return ListTile(
      title: Text(name),
      trailing: provider.currentLanguage == code
          ? const Icon(Icons.check, color: Colors.green)
          : null,
      onTap: () async {
        provider.setLanguage(code);
        final prefs = await SharedPreferences.getInstance();
        await prefs.setString('language', code);
        if (context.mounted) {
          Navigator.pop(context);
        }
      },
    );
  }

  String _getLanguageName(String code) {
    switch (code) {
      case 'bn':
        return 'বাংলা';
      case 'ar':
        return 'العربية';
      case 'ur':
        return 'اردو';
      default:
        return 'English';
    }
  }
}


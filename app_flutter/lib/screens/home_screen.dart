import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/language_provider.dart';
import '../providers/pilgrim_provider.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final languageProvider = Provider.of<LanguageProvider>(context);
    
    return Scaffold(
      appBar: AppBar(
        title: Text(_getTitle(languageProvider.currentLanguage)),
        backgroundColor: const Color(0xFF1B5E20),
        actions: [
          IconButton(
            icon: const Icon(Icons.settings),
            onPressed: () {
              Navigator.pushNamed(context, '/settings');
            },
          ),
        ],
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // Safety Alerts Card
            _buildAlertCard(context, languageProvider.currentLanguage),
            const SizedBox(height: 20),
            
            // Main Actions Grid
            GridView.count(
              crossAxisCount: 2,
              shrinkWrap: true,
              physics: const NeverScrollableScrollPhysics(),
              crossAxisSpacing: 15,
              mainAxisSpacing: 15,
              children: [
                _buildActionCard(
                  context,
                  Icons.home,
                  _getText('find_tent', languageProvider.currentLanguage),
                  Colors.green,
                  () => _navigateToTent(context),
                ),
                _buildActionCard(
                  context,
                  Icons.hotel,
                  _getText('find_hotel', languageProvider.currentLanguage),
                  Colors.blue,
                  () => _navigateToHotel(context),
                ),
                _buildActionCard(
                  context,
                  Icons.chat,
                  _getText('chatbot', languageProvider.currentLanguage),
                  Colors.orange,
                  () => Navigator.pushNamed(context, '/chatbot'),
                ),
                _buildActionCard(
                  context,
                  Icons.book,
                  _getText('ritual_guide', languageProvider.currentLanguage),
                  Colors.purple,
                  () => Navigator.pushNamed(context, '/ritual'),
                ),
                _buildActionCard(
                  context,
                  Icons.warning,
                  _getText('emergency', languageProvider.currentLanguage),
                  Colors.red,
                  () => Navigator.pushNamed(context, '/emergency'),
                ),
                _buildActionCard(
                  context,
                  Icons.map,
                  _getText('navigation', languageProvider.currentLanguage),
                  Colors.teal,
                  () => Navigator.pushNamed(context, '/navigation'),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildAlertCard(BuildContext context, String language) {
    return Card(
      color: Colors.orange.shade50,
      child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Row(
          children: [
            const Icon(Icons.warning_amber, color: Colors.orange, size: 40),
            const SizedBox(width: 15),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    _getText('safety_alerts', language),
                    style: const TextStyle(
                      fontWeight: FontWeight.bold,
                      fontSize: 16,
                    ),
                  ),
                  const SizedBox(height: 5),
                  Text(
                    _getText('check_alerts', language),
                    style: const TextStyle(fontSize: 14),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildActionCard(
    BuildContext context,
    IconData icon,
    String title,
    Color color,
    VoidCallback onTap,
  ) {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
      ),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(12),
        child: Container(
          padding: const EdgeInsets.all(16),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(icon, size: 50, color: color),
              const SizedBox(height: 10),
              Text(
                title,
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w600,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  void _navigateToTent(BuildContext context) {
    Navigator.pushNamed(
      context,
      '/navigation',
      arguments: {'type': 'tent'},
    );
  }

  void _navigateToHotel(BuildContext context) {
    Navigator.pushNamed(
      context,
      '/navigation',
      arguments: {'type': 'hotel'},
    );
  }

  String _getTitle(String language) {
    switch (language) {
      case 'bn':
        return 'হোম';
      case 'ar':
        return 'الرئيسية';
      case 'ur':
        return 'ہوم';
      default:
        return 'Home';
    }
  }

  String _getText(String key, String language) {
    final texts = {
      'find_tent': {'bn': 'আমার তাবু', 'ar': 'خيمتي', 'ur': 'میرا خیمہ', 'en': 'Find My Tent'},
      'find_hotel': {'bn': 'আমার হোটেল', 'ar': 'فندقي', 'ur': 'میرا ہوٹل', 'en': 'Find My Hotel'},
      'chatbot': {'bn': 'চ্যাটবট', 'ar': 'محادثة', 'ur': 'چیٹ بوٹ', 'en': 'Chatbot'},
      'ritual_guide': {'bn': 'রীতি নির্দেশিকা', 'ar': 'دليل الطقوس', 'ur': 'رسم گائیڈ', 'en': 'Ritual Guide'},
      'emergency': {'bn': 'জরুরি', 'ar': 'طوارئ', 'ur': 'ایمرجنسی', 'en': 'Emergency'},
      'navigation': {'bn': 'নেভিগেশন', 'ar': 'ملاحة', 'ur': 'نیویگیشن', 'en': 'Navigation'},
      'safety_alerts': {'bn': 'নিরাপত্তা সতর্কতা', 'ar': 'تنبيهات السلامة', 'ur': 'حفاظتی انتباہات', 'en': 'Safety Alerts'},
      'check_alerts': {'bn': 'সতর্কতা পরীক্ষা করুন', 'ar': 'تحقق من التنبيهات', 'ur': 'انتباہات چیک کریں', 'en': 'Check alerts'},
    };
    return texts[key]?[language] ?? texts[key]?['en'] ?? key;
  }
}


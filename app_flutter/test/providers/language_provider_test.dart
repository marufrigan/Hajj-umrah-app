import 'package:flutter_test/flutter_test.dart';
import 'package:hajj_umrah_assistant/providers/language_provider.dart';

void main() {
  group('LanguageProvider Tests', () {
    test('initial language is Bangla', () {
      final provider = LanguageProvider();
      expect(provider.currentLanguage, 'bn');
    });

    test('setLanguage updates current language', () {
      final provider = LanguageProvider();
      
      provider.setLanguage('en');
      expect(provider.currentLanguage, 'en');
      
      provider.setLanguage('ar');
      expect(provider.currentLanguage, 'ar');
      
      provider.setLanguage('ur');
      expect(provider.currentLanguage, 'ur');
    });

    test('setLanguage notifies listeners', () {
      final provider = LanguageProvider();
      var notified = false;
      
      provider.addListener(() {
        notified = true;
      });
      
      provider.setLanguage('en');
      expect(notified, true);
    });
  });
}


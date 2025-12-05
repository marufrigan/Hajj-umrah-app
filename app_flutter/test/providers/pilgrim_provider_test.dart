import 'package:flutter_test/flutter_test.dart';
import 'package:hajj_umrah_assistant/providers/pilgrim_provider.dart';

void main() {
  group('PilgrimProvider Tests', () {
    test('initial state is null', () {
      final provider = PilgrimProvider();
      expect(provider.pilgrimId, isNull);
      expect(provider.name, isNull);
      expect(provider.phone, isNull);
    });

    test('setPilgrim updates all fields', () {
      final provider = PilgrimProvider();
      
      provider.setPilgrim('123', 'Ahmed Ali', '+1234567890');
      
      expect(provider.pilgrimId, '123');
      expect(provider.name, 'Ahmed Ali');
      expect(provider.phone, '+1234567890');
    });

    test('clearPilgrim resets all fields', () {
      final provider = PilgrimProvider();
      
      provider.setPilgrim('123', 'Ahmed Ali', '+1234567890');
      provider.clearPilgrim();
      
      expect(provider.pilgrimId, isNull);
      expect(provider.name, isNull);
      expect(provider.phone, isNull);
    });
  });
}


import 'package:flutter/foundation.dart';

class PilgrimProvider with ChangeNotifier {
  String? _pilgrimId;
  String? _name;
  String? _phone;

  String? get pilgrimId => _pilgrimId;
  String? get name => _name;
  String? get phone => _phone;

  void setPilgrim(String id, String name, String phone) {
    _pilgrimId = id;
    _name = name;
    _phone = phone;
    notifyListeners();
  }

  void clearPilgrim() {
    _pilgrimId = null;
    _name = null;
    _phone = null;
    notifyListeners();
  }
}


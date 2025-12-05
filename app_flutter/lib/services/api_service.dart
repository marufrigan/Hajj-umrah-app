import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {
  static const String baseUrl = 'http://localhost:8000'; // Change to your backend URL

  static Future<Map<String, dynamic>> sendChatMessage(
    String message,
    String language,
  ) async {
    final response = await http.post(
      Uri.parse('$baseUrl/chatbot/message'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({
        'message': message,
        'language': language,
      }),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to send message');
    }
  }

  static Future<Map<String, dynamic>> getTentLocation(String pilgrimId) async {
    final response = await http.get(
      Uri.parse('$baseUrl/location/tent/$pilgrimId'),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to get tent location');
    }
  }

  static Future<Map<String, dynamic>> getHotelLocation(String pilgrimId) async {
    final response = await http.get(
      Uri.parse('$baseUrl/location/hotel/$pilgrimId'),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to get hotel location');
    }
  }

  static Future<Map<String, dynamic>> registerPilgrim(
    String name,
    String phone,
    String language,
  ) async {
    final response = await http.post(
      Uri.parse('$baseUrl/pilgrim/register'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({
        'name': name,
        'phone': phone,
        'language': language,
      }),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to register pilgrim');
    }
  }

  static Future<List<dynamic>> getHeatAlerts() async {
    final response = await http.get(
      Uri.parse('$baseUrl/alerts/heat'),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to get heat alerts');
    }
  }

  static Future<List<dynamic>> getCrowdAlerts() async {
    final response = await http.get(
      Uri.parse('$baseUrl/alerts/crowd'),
    );

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to get crowd alerts');
    }
  }
}


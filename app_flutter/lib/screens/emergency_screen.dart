import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

class EmergencyScreen extends StatelessWidget {
  const EmergencyScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Emergency / জরুরি'),
        backgroundColor: Colors.red,
      ),
      body: Padding(
        padding: const EdgeInsets.all(20.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            const Icon(
              Icons.warning,
              size: 80,
              color: Colors.red,
            ),
            const SizedBox(height: 20),
            const Text(
              'Emergency Help',
              textAlign: TextAlign.center,
              style: TextStyle(
                fontSize: 24,
                fontWeight: FontWeight.bold,
              ),
            ),
            const SizedBox(height: 10),
            const Text(
              'জরুরি সাহায্য',
              textAlign: TextAlign.center,
              style: TextStyle(
                fontSize: 20,
                color: Colors.grey,
              ),
            ),
            const SizedBox(height: 40),
            _buildEmergencyButton(
              context,
              'Call 999',
              '৯৯৯ নম্বরে কল করুন',
              Icons.phone,
              Colors.red,
              () => _callEmergency('999'),
            ),
            const SizedBox(height: 15),
            _buildEmergencyButton(
              context,
              'Police',
              'পুলিশ',
              Icons.local_police,
              Colors.blue,
              () => _callEmergency('999'),
            ),
            const SizedBox(height: 15),
            _buildEmergencyButton(
              context,
              'Ambulance',
              'অ্যাম্বুলেন্স',
              Icons.local_hospital,
              Colors.red,
              () => _callEmergency('997'),
            ),
            const SizedBox(height: 15),
            _buildEmergencyButton(
              context,
              'Fire Department',
              'অগ্নিনির্বাপক',
              Icons.fire_truck,
              Colors.orange,
              () => _callEmergency('998'),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildEmergencyButton(
    BuildContext context,
    String title,
    String subtitle,
    IconData icon,
    Color color,
    VoidCallback onTap,
  ) {
    return Card(
      elevation: 4,
      child: ListTile(
        leading: Icon(icon, color: color, size: 40),
        title: Text(title, style: const TextStyle(fontWeight: FontWeight.bold)),
        subtitle: Text(subtitle),
        trailing: const Icon(Icons.arrow_forward_ios),
        onTap: onTap,
      ),
    );
  }

  Future<void> _callEmergency(String number) async {
    final uri = Uri.parse('tel:$number');
    if (await canLaunchUrl(uri)) {
      await launchUrl(uri);
    }
  }
}


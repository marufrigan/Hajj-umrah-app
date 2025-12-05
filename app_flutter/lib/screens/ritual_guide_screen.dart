import 'package:flutter/material.dart';

class RitualGuideScreen extends StatelessWidget {
  const RitualGuideScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Ritual Guide / রীতি নির্দেশিকা'),
        backgroundColor: const Color(0xFF1B5E20),
      ),
      body: ListView(
        padding: const EdgeInsets.all(16.0),
        children: [
          _buildRitualCard(
            'Hajj Rituals',
            'হজ্জ রীতি',
            [
              '1. Ihram - Enter state of consecration',
              '2. Tawaf - Circumambulation of Kaaba',
              '3. Sai - Walking between Safa and Marwa',
              '4. Arafat - Standing at Mount Arafat',
              '5. Muzdalifah - Night stay',
              '6. Jamarat - Stoning the devil',
              '7. Sacrifice - Qurbani',
              '8. Tawaf al-Ifadah',
              '9. Final Tawaf',
            ],
          ),
          const SizedBox(height: 15),
          _buildRitualCard(
            'Umrah Rituals',
            'ওমরাহ রীতি',
            [
              '1. Ihram - Enter state of consecration',
              '2. Tawaf - 7 rounds around Kaaba',
              '3. Sai - 7 rounds between Safa and Marwa',
              '4. Hair cutting/shaving',
            ],
          ),
        ],
      ),
    );
  }

  Widget _buildRitualCard(String title, String subtitle, List<String> steps) {
    return Card(
      elevation: 4,
      child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              title,
              style: const TextStyle(
                fontSize: 20,
                fontWeight: FontWeight.bold,
              ),
            ),
            Text(
              subtitle,
              style: const TextStyle(
                fontSize: 16,
                color: Colors.grey,
              ),
            ),
            const Divider(),
            ...steps.map((step) => Padding(
                  padding: const EdgeInsets.symmetric(vertical: 8.0),
                  child: Row(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Icon(Icons.check_circle, color: Colors.green, size: 20),
                      const SizedBox(width: 10),
                      Expanded(child: Text(step)),
                    ],
                  ),
                )),
          ],
        ),
      ),
    );
  }
}


import 'package:flutter/material.dart';
import 'package:google_maps_flutter/google_maps_flutter.dart';
import 'package:geolocator/geolocator.dart';
import 'package:provider/provider.dart';
import '../providers/pilgrim_provider.dart';
import '../services/api_service.dart';

class NavigationScreen extends StatefulWidget {
  const NavigationScreen({super.key});

  @override
  State<NavigationScreen> createState() => _NavigationScreenState();
}

class _NavigationScreenState extends State<NavigationScreen> {
  GoogleMapController? _mapController;
  Position? _currentPosition;
  LatLng? _destination;
  String? _destinationName;

  @override
  void initState() {
    super.initState();
    _getCurrentLocation();
    _loadDestination();
  }

  Future<void> _getCurrentLocation() async {
    bool serviceEnabled = await Geolocator.isLocationServiceEnabled();
    if (!serviceEnabled) {
      _showError('Location services are disabled');
      return;
    }

    LocationPermission permission = await Geolocator.checkPermission();
    if (permission == LocationPermission.denied) {
      permission = await Geolocator.requestPermission();
      if (permission == LocationPermission.denied) {
        _showError('Location permissions are denied');
        return;
      }
    }

    Position position = await Geolocator.getCurrentPosition();
    setState(() {
      _currentPosition = position;
    });
  }

  Future<void> _loadDestination() async {
    final args = ModalRoute.of(context)?.settings.arguments as Map<String, dynamic>?;
    final type = args?['type'] ?? 'tent';
    final pilgrimProvider = Provider.of<PilgrimProvider>(context, listen: false);
    
    if (pilgrimProvider.pilgrimId == null) {
      _showError('Pilgrim not registered');
      return;
    }

    try {
      final location = type == 'tent'
          ? await ApiService.getTentLocation(pilgrimProvider.pilgrimId!)
          : await ApiService.getHotelLocation(pilgrimProvider.pilgrimId!);
      
      setState(() {
        _destination = LatLng(location['gps_lat'], location['gps_lng']);
        _destinationName = location['name'] ?? location['block'] ?? 'Destination';
      });
    } catch (e) {
      _showError('Failed to load destination: $e');
    }
  }

  void _showError(String message) {
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text(message)),
    );
  }

  @override
  Widget build(BuildContext context) {
    if (_currentPosition == null || _destination == null) {
      return const Scaffold(
        body: Center(child: CircularProgressIndicator()),
      );
    }

    return Scaffold(
      appBar: AppBar(
        title: Text(_destinationName ?? 'Navigation'),
        backgroundColor: const Color(0xFF1B5E20),
      ),
      body: GoogleMap(
        initialCameraPosition: CameraPosition(
          target: LatLng(_currentPosition!.latitude, _currentPosition!.longitude),
          zoom: 15,
        ),
        onMapCreated: (controller) {
          _mapController = controller;
        },
        markers: {
          Marker(
            markerId: const MarkerId('current'),
            position: LatLng(_currentPosition!.latitude, _currentPosition!.longitude),
            icon: BitmapDescriptor.defaultMarkerWithHue(BitmapDescriptor.hueBlue),
          ),
          Marker(
            markerId: const MarkerId('destination'),
            position: _destination!,
            icon: BitmapDescriptor.defaultMarkerWithHue(BitmapDescriptor.hueRed),
          ),
        },
        myLocationEnabled: true,
        myLocationButtonEnabled: true,
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: () {
          _mapController?.animateCamera(
            CameraUpdate.newLatLngZoom(_destination!, 15),
          );
        },
        child: const Icon(Icons.navigation),
      ),
    );
  }
}


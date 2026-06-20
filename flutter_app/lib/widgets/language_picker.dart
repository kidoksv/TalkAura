import 'package:flutter/material.dart';
import '../utils/constants.dart';

class LanguagePicker extends StatelessWidget {
  const LanguagePicker({super.key, required this.value, required this.onChanged, this.allowAuto = true});

  final String value;
  final bool allowAuto;
  final ValueChanged<String> onChanged;

  @override
  Widget build(BuildContext context) {
    final entries = languages.entries.where((e) => allowAuto || e.key != 'auto').toList();
    return DropdownButtonFormField<String>(
      value: value,
      items: entries.map((e) => DropdownMenuItem(value: e.key, child: Text(e.value))).toList(),
      onChanged: (v) {
        if (v != null) onChanged(v);
      },
    );
  }
}

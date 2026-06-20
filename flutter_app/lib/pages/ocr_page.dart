import 'package:dio/dio.dart';
import 'package:file_picker/file_picker.dart';
import 'package:flutter/material.dart';
import '../services/translation_service.dart';
import '../widgets/app_shell.dart';

class OcrPage extends StatefulWidget {
  const OcrPage({super.key});

  @override
  State<OcrPage> createState() => _OcrPageState();
}

class _OcrPageState extends State<OcrPage> {
  final service = TranslationService();
  Map<String, dynamic>? result;

  Future<void> pick() async {
    final file = await FilePicker.platform.pickFiles(type: FileType.image, withData: true);
    if (file == null) return;
    final bytes = file.files.single.bytes;
    if (bytes == null) return;
    final multipart = MultipartFile.fromBytes(bytes, filename: file.files.single.name);
    result = await service.ocr(multipart, 'en', 'zh');
    setState(() {});
  }

  @override
  Widget build(BuildContext context) {
    return AppShell(
      title: 'OCR翻译',
      child: ListView(padding: const EdgeInsets.all(16), children: [
        FilledButton.icon(onPressed: pick, icon: const Icon(Icons.image_search), label: const Text('上传图片识别并翻译')),
        if (result != null) Card(child: Padding(padding: const EdgeInsets.all(16), child: Text('识别结果:\n${result!['recognized_text']}\n\n翻译结果:\n${result!['translated_text']}'))),
        const SizedBox(height: 12),
        const Text('相机实时翻译使用 Flutter Camera 采集帧，可将帧压缩后调用同一 OCR 接口并在预览层覆盖结果。'),
      ]),
    );
  }
}

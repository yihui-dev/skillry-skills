// Apple Vision person cut-out for Skillry Motion (macOS 12 or later). scripts/matte.mjs compiles and runs it.
//
//   matte-vision <width> <height> [accurate|balanced]
//
// Reads raw BGRA frames of <width> x <height> from stdin and writes one 8-bit alpha mask per frame
// (same size, 255 = person) to stdout. One stateful request runs over the whole clip, so Vision can keep
// the cut-out steady from frame to frame.
import Accelerate
import CoreVideo
import Foundation
import Vision

func fail(_ message: String, _ code: Int32) -> Never {
  FileHandle.standardError.write((message + "\n").data(using: .utf8)!)
  exit(code)
}

let args = CommandLine.arguments
guard args.count >= 3, let width = Int(args[1]), let height = Int(args[2]), width > 0, height > 0 else {
  fail("usage: matte-vision <width> <height> [accurate|balanced]", 2)
}
guard #available(macOS 12.0, *) else { fail("Apple Vision person segmentation needs macOS 12 or later", 3) }

let request = VNGeneratePersonSegmentationRequest()
request.qualityLevel = (args.count > 3 && args[3] == "balanced") ? .balanced : .accurate
request.outputPixelFormat = kCVPixelFormatType_OneComponent8
let sequence = VNSequenceRequestHandler()

var frameBuffer: CVPixelBuffer?
let attributes = [kCVPixelBufferIOSurfacePropertiesKey: [:]] as CFDictionary
guard CVPixelBufferCreate(kCFAllocatorDefault, width, height, kCVPixelFormatType_32BGRA, attributes, &frameBuffer) == kCVReturnSuccess,
  let frame = frameBuffer
else { fail("could not allocate a frame buffer", 4) }

let frameBytes = width * height * 4
let input = FileHandle.standardInput
let output = FileHandle.standardOutput
var mask = [UInt8](repeating: 0, count: width * height)
var pending = Data()
var frames = 0

func readFrame() -> Data? {
  while pending.count < frameBytes {
    let chunk = input.readData(ofLength: max(frameBytes - pending.count, 1 << 16))
    if chunk.isEmpty { return nil }
    pending.append(chunk)
  }
  let data = pending.prefix(frameBytes)
  pending.removeFirst(frameBytes)
  return Data(data)
}

while let data = readFrame() {
  CVPixelBufferLockBaseAddress(frame, [])
  let base = CVPixelBufferGetBaseAddress(frame)!.assumingMemoryBound(to: UInt8.self)
  let rowBytes = CVPixelBufferGetBytesPerRow(frame)
  data.withUnsafeBytes { (raw: UnsafeRawBufferPointer) in
    let src = raw.bindMemory(to: UInt8.self).baseAddress!
    for y in 0..<height { memcpy(base + y * rowBytes, src + y * width * 4, width * 4) }
  }
  CVPixelBufferUnlockBaseAddress(frame, [])

  var wrote = false
  do {
    try sequence.perform([request], on: frame)
    if let result = request.results?.first {
      let buffer = result.pixelBuffer
      CVPixelBufferLockBaseAddress(buffer, .readOnly)
      var src = vImage_Buffer(
        data: CVPixelBufferGetBaseAddress(buffer),
        height: vImagePixelCount(CVPixelBufferGetHeight(buffer)),
        width: vImagePixelCount(CVPixelBufferGetWidth(buffer)),
        rowBytes: CVPixelBufferGetBytesPerRow(buffer))
      let status = mask.withUnsafeMutableBytes { (dst: UnsafeMutableRawBufferPointer) -> vImage_Error in
        var out = vImage_Buffer(
          data: dst.baseAddress, height: vImagePixelCount(height), width: vImagePixelCount(width), rowBytes: width)
        return vImageScale_Planar8(&src, &out, nil, vImage_Flags(kvImageHighQualityResampling))
      }
      CVPixelBufferUnlockBaseAddress(buffer, .readOnly)
      wrote = status == kvImageNoError
    }
  } catch {
    FileHandle.standardError.write("frame \(frames): \(error.localizedDescription)\n".data(using: .utf8)!)
  }
  if !wrote { for i in 0..<mask.count { mask[i] = 0 } }
  output.write(Data(mask))
  frames += 1
}
FileHandle.standardError.write("matte-vision: \(frames) frames\n".data(using: .utf8)!)

import AVFoundation
import Foundation
import Vision

// Decode a local file to on-device Vision text regions. No suggestions or correction.
// Restrict to one frame at a time, save text and normalized rectangles only.
guard CommandLine.arguments.count == 2 else {
    fatalError("Pass one local copy of the 2009 film")
}
let file = URL(fileURLWithPath: CommandLine.arguments[1])
let asset = AVURLAsset(url: file)
let reader = try AVAssetReader(asset: asset)
guard let track = asset.tracks(withMediaType: .video).first else {fatalError("no track")}
let output = AVAssetReaderTrackOutput(track: track,outputSettings: [
    kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_420YpCbCr8BiPlanarVideoRange
])
output.alwaysCopiesSampleData = false
reader.add(output)
guard reader.startReading() else { fatalError("cannot read video") }
var n=0
var count=0
var body = Set<Int>()
var regions = 0
var viking = 0
while let sample = output.copyNextSampleBuffer() {
    try autoreleasepool {
        if n < 4452 {
            let time = CMSampleBufferGetPresentationTimeStamp(sample)
            precondition(abs(time.seconds - Double(n) * 1001 / 24000) < 0.00001)
            guard let img = CMSampleBufferGetImageBuffer(sample) else {fatalError("unreadable")}
            let request = VNRecognizeTextRequest()
            request.recognitionLevel = .accurate
            request.usesLanguageCorrection = false
            request.recognitionLanguages = ["en-US"]
            request.minimumTextHeight = 0.008
            let handler = VNImageRequestHandler(cvPixelBuffer:img,orientation:.up,options:[:])
            try handler.perform([request])
            for obs in request.results ?? [] {
                if let candidate = obs.topCandidates(1).first {
                    if (58...4389).contains(n) {
                        body.insert(n)
                        regions += 1
                        if candidate.string == "VIKING" { viking += 1 }
                    }
                    let b = obs.boundingBox
                    let row: [String:Any] = ["n": n,"s": time.seconds,"confidence":candidate.confidence,
                        "xywh":[b.minX*1920, (1-b.maxY)*1080, b.width*1920, b.height*1080],
                        "text":candidate.string]
                    let data=try JSONSerialization.data(withJSONObject:row,options:.sortedKeys)
                    print(String(decoding:data,as:UTF8.self))
                }
            }
            count+=1
        }
    }
    n+=1
    if n%240==0 {fflush(stdout)}
}
precondition(reader.status == .completed && n==4452 && count==4452)
FileHandle.standardError.write(Data("Completed \(n) frames, examined \(count)\n".utf8))
FileHandle.standardError.write(Data("Body frames with reads \(body.count), regions \(regions), VIKING \(viking)\n".utf8))

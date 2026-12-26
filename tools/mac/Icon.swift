import AppKit
import CoreGraphics

let folder = URL(fileURLWithPath:CommandLine.arguments[1])
for point in [16,32,128,256,512] {
    for scale in [1,2] {
        let n = point*scale
        let ctx = CGContext(data:nil,width:n,height:n,bitsPerComponent:8,bytesPerRow:n*4,
                            space:CGColorSpaceCreateDeviceRGB(),bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue)!
        let factor=Double(n)/1024
        ctx.scaleBy(x:factor,y:factor)
        ctx.addPath(CGPath(roundedRect:CGRect(x:90,y:90,width:844,height:844),
                           cornerWidth:192,cornerHeight:192,transform:nil))
        ctx.clip()
        let colors = [CGColor(red:0.03,green:0.21,blue:0.22,alpha:1),
                      CGColor(red:0.08,green:0.48,blue:0.36,alpha:1)]
        let gradient=CGGradient(colorsSpace:CGColorSpaceCreateDeviceRGB(),colors:colors as CFArray,locations:nil)!
        ctx.drawLinearGradient(gradient,start:.zero,end:CGPoint(x:800,y:1024),options:[])
        for (i,h) in [110,275,462,243,378,198,90].enumerated() {
            let rect=CGRect(x:212+i*90,y:512-h/2,width:60,height:h)
            ctx.addPath(CGPath(roundedRect:rect,cornerWidth:30,cornerHeight:30,transform:nil))
            ctx.setFillColor(CGColor(red:0.82,green:0.98,blue:0.65,alpha:1))
            ctx.fillPath()
        }
        let file="icon_\(point)x\(point)"+(scale==2 ? "@2x":"")+".png"
        let image=NSBitmapImageRep(cgImage:ctx.makeImage()!)
        try image.representation(using:.png,properties:[:])!.write(to:folder.appendingPathComponent(file))
    }
}

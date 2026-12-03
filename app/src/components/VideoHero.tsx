export default function VideoHero() {
  return (
    <section className="relative w-full h-[600px] bg-black overflow-hidden">
      {/* Video Background */}
      <video
        autoPlay
        muted
        loop
        playsInline
        className="absolute top-0 left-0 w-full h-full object-cover opacity-60"
        poster="/images/video-poster.jpg" // Optional fallback image
      >
        <source src="/videos/build-demo.mp4" type="video/mp4" />
        Your browser does not support the video tag.
      </video>

      {/* Overlay Content */}
      <div className="absolute top-0 left-0 w-full h-full flex flex-col items-center justify-center text-white p-4">
        <h1 className="text-4xl md:text-6xl font-bold mb-4 text-center">
          Simplify Your Business With AI.
          <br />
          One Payment. Lifetime Access.
        </h1>
        <p className="text-xl md:text-2xl mb-8 text-center max-w-2xl">
          Stop paying monthly subscriptions. Get a complete, tested, production-ready AI automation setup delivered as a digital product.
        </p>
        <div className="flex gap-4">
          <a href="/#packages" className="px-8 py-3 bg-teal-600 hover:bg-teal-700 text-white rounded-full font-semibold transition">
            View Packages
          </a>
          <a href="/consultation" className="px-8 py-3 border-2 border-white hover:bg-white hover:text-black text-white rounded-full font-semibold transition">
            Free Consultation
          </a>
        </div>
      </div>
    </section>
  )
}

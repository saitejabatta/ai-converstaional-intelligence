"use client"

import { useState } from "react"

import {
  Home,
  Upload,
  BarChart3,
  Brain,
  History,
  Settings,
  PanelLeftClose,
  PanelLeftOpen
} from "lucide-react"

import { motion } from "framer-motion"

import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  ResponsiveContainer
} from "recharts"

import { analyzeMeeting } from "@/lib/api"

export default function HomePage() {

  const [activeTab, setActiveTab] = useState("Home")

  const [sidebarOpen, setSidebarOpen] = useState(true)

  const [file, setFile] = useState<File | null>(null)

  const [loading, setLoading] = useState(false)

  const [result, setResult] = useState<any>(null)

  async function handleUpload() {

    if (!file) return

    try {

      setLoading(true)

      const data = await analyzeMeeting(file)

      setResult(data)

      setActiveTab("Analytics")

    } catch (error) {

      console.error(error)

      alert("Analysis failed")

    } finally {

      setLoading(false)
    }
  }

  const totalChunks =
    result?.analysis?.chunk_analysis?.length || 0

  const neutralChunks =
    totalChunks -
    result?.analysis?.positive_chunks -
    result?.analysis?.negative_chunks

  const chartData = result
    ? [
        {
          name: "Positive",
          value: result.analysis.positive_chunks
        },
        {
          name: "Negative",
          value: result.analysis.negative_chunks
        },
        {
          name: "Neutral",
          value: neutralChunks
        }
      ]
    : []

  const COLORS = [
    "#34d399",
    "#fb7185",
    "#a78bfa"
  ]

  const menuItems = [

    {
      icon: Home,
      label: "Home"
    },

    {
      icon: Upload,
      label: "Upload"
    },

    {
      icon: BarChart3,
      label: "Analytics"
    },

    {
      icon: Brain,
      label: "AI Insights"
    },

    {
      icon: History,
      label: "History"
    },

    {
      icon: Settings,
      label: "Settings"
    }
  ]

  const featureCards = [

    {
      title: "Upload Meeting",
      color: "from-fuchsia-500/20 to-violet-500/20",
      border: "border-fuchsia-500/30",
      icon: "🎙️",
      desc: "Upload audio files and let AI analyze the entire conversation."
    },

    {
      title: "Analytics",
      color: "from-cyan-500/20 to-blue-500/20",
      border: "border-cyan-500/30",
      icon: "📊",
      desc: "Explore deep analytics and visualizations of your meetings."
    },

    {
      title: "AI Insights",
      color: "from-emerald-500/20 to-green-500/20",
      border: "border-emerald-500/30",
      icon: "🧠",
      desc: "Get AI-powered insights and recommendations instantly."
    },

    {
      title: "Meeting History",
      color: "from-orange-500/20 to-red-500/20",
      border: "border-orange-500/30",
      icon: "🗂️",
      desc: "View and search all your previously analyzed meetings."
    }
  ]

  return (

    <main className="relative min-h-screen overflow-hidden bg-[#050816] text-white">

      {/* Background Layers */}

      <div className="
        absolute
        inset-0
        bg-[radial-gradient(circle_at_top_right,#9333ea33,transparent_35%)]
      " />

      <div className="
        absolute
        inset-0
        bg-[radial-gradient(circle_at_bottom_left,#06b6d433,transparent_35%)]
      " />

      <div className="
        absolute
        inset-0
        bg-[linear-gradient(to_bottom_right,#020617,#050816,#020617)]
      " />

      {/* Light Beam */}

      <div className="
        absolute
        top-[-250px]
        right-[5%]
        h-[800px]
        w-[600px]
        rotate-[20deg]
        bg-gradient-to-b
        from-fuchsia-500/30
        via-cyan-500/10
        to-transparent
        blur-3xl
      " />

      {/* Extra Ambient Glow */}

      <div className="
        absolute
        bottom-[-200px]
        left-[-100px]
        h-[500px]
        w-[500px]
        rounded-full
        bg-cyan-500/10
        blur-3xl
      " />

      {/* Main Layout */}

      <div className="relative z-10 flex min-h-screen">

        {/* Sidebar */}

        <aside
          className={`
            ${sidebarOpen ? "w-[260px]" : "w-[90px]"}
            transition-all
            duration-500
            border-r
            border-white/10
            bg-black/20
            backdrop-blur-xl
            p-6
            flex
            flex-col
            justify-between
          `}
        >

          <div>

            {/* Top */}

            <div className="flex items-center justify-between mb-10">

              {sidebarOpen && (

                <div>

                  <h1 className="text-4xl font-black">

                    MeetAI

                  </h1>

                  <p className="text-gray-400 mt-2 text-sm">

                    AI Meeting Intelligence

                  </p>

                </div>
              )}

              <button
                onClick={() => setSidebarOpen(!sidebarOpen)}
                className="
                  rounded-xl
                  bg-white/5
                  border
                  border-white/10
                  p-3
                  hover:bg-white/10
                  transition
                "
              >

                {sidebarOpen
                  ? <PanelLeftClose size={20} />
                  : <PanelLeftOpen size={20} />}

              </button>

            </div>

            {/* Navigation */}

            <div className="space-y-4">

              {menuItems.map((item, index) => {

                const Icon = item.icon

                return (

                  <motion.div
                    key={index}

                    onClick={() => setActiveTab(item.label)}

                    whileHover={{
                      scale: 1.05,
                      x: 6
                    }}

                    transition={{
                      type: "spring",
                      stiffness: 300
                    }}

                    className={`
                      relative
                      overflow-hidden
                      flex
                      items-center
                      gap-4
                      rounded-2xl
                      border
                      border-white/10
                      px-5
                      py-4
                      cursor-pointer
                      transition-all
                      duration-300

                      ${activeTab === item.label
                        ? "bg-gradient-to-r from-fuchsia-500/20 to-cyan-500/20 shadow-[0_0_25px_rgba(168,85,247,0.3)]"
                        : "bg-white/5 hover:bg-white/10"}
                    `}
                  >

                    {/* Glow */}

                    <div className="
                      absolute
                      inset-0
                      opacity-0
                      hover:opacity-100
                      transition
                      duration-500
                      bg-gradient-to-r
                      from-fuchsia-500/10
                      to-cyan-500/10
                    " />

                    <Icon
                      className="relative z-10"
                      size={22}
                    />

                    {sidebarOpen && (

                      <span className="relative z-10 text-lg">

                        {item.label}

                      </span>
                    )}

                  </motion.div>
                )
              })}

            </div>

          </div>

          {/* Status */}

          <div className="
            rounded-3xl
            border
            border-white/10
            bg-white/5
            p-6
          ">

            {sidebarOpen && (

              <>
                <p className="text-gray-400 mb-3">

                  AI Status

                </p>

                <div className="flex items-center gap-3">

                  <div className="
                    h-3
                    w-3
                    rounded-full
                    bg-green-400
                    animate-pulse
                  " />

                  <span className="text-green-400">

                    Online

                  </span>

                </div>

              </>
            )}

          </div>

        </aside>

        {/* Main Content */}

        <section className="flex-1 px-12 py-12 overflow-y-auto">

          {/* HOME */}

          {activeTab === "Home" && (

            <div>

              {/* Hero */}

              <div className="
                flex
                flex-col
                xl:flex-row
                items-center
                justify-between
                gap-16
              ">

                {/* Left */}

                <div className="max-w-3xl">

                  <div className="
                    inline-flex
                    items-center
                    rounded-full
                    border
                    border-fuchsia-500/30
                    bg-fuchsia-500/10
                    px-5
                    py-2
                    text-sm
                    text-fuchsia-300
                    mb-8
                  ">

                    ✨ Enterprise AI Intelligence Platform

                  </div>

                  <h1 className="
                    text-7xl
                    font-black
                    leading-[1.1]
                    tracking-tight
                  ">

                    Understand every

                    <span className="text-fuchsia-400">

                      {" "}conversation.

                    </span>

                    <br />

                    Drive every

                    <span className="text-cyan-400">

                      {" "}outcome.

                    </span>

                  </h1>

                  <p className="
                    mt-8
                    max-w-3xl
                    text-xl
                    leading-9
                    text-gray-400
                  ">

                    AI agents that listen, analyze and deliver actionable
                    intelligence from your meetings.

                  </p>

                </div>

                {/* Orb */}

                <div className="relative hidden xl:flex items-center justify-center">

                  {/* Glow */}

                  <div className="
                    absolute
                    h-[450px]
                    w-[450px]
                    rounded-full
                    bg-fuchsia-500/20
                    blur-3xl
                  " />

                  {/* Rotating Orb */}

                  <motion.div

                    animate={{
                      rotate: 360
                    }}

                    transition={{
                      repeat: Infinity,
                      duration: 25,
                      ease: "linear"
                    }}

                    className="
                      relative
                      flex
                      items-center
                      justify-center
                      h-[380px]
                      w-[380px]
                      rounded-full
                      border
                      border-cyan-400/30
                      bg-gradient-to-br
                      from-fuchsia-500/30
                      via-cyan-500/10
                      to-transparent
                      backdrop-blur-xl
                      shadow-[0_0_120px_rgba(168,85,247,0.4)]
                    "
                  >

                    {/* Core */}

                    <div className="
                      h-[220px]
                      w-[220px]
                      rounded-full
                      bg-gradient-to-br
                      from-fuchsia-500
                      to-cyan-500
                      opacity-80
                      blur-2xl
                    " />

                    {/* Rings */}

                    <div className="
                      absolute
                      h-[420px]
                      w-[420px]
                      rounded-full
                      border
                      border-fuchsia-400/20
                    " />

                    <div className="
                      absolute
                      h-[480px]
                      w-[480px]
                      rounded-full
                      border
                      border-cyan-400/10
                    " />

                  </motion.div>

                </div>

              </div>

              {/* Feature Cards */}

              <div className="
                mt-16
                grid
                grid-cols-1
                md:grid-cols-2
                xl:grid-cols-4
                gap-8
              ">

                {featureCards.map((card, index) => (

                  <motion.div
                    key={index}

                    onClick={() => {

                      if (card.title === "Upload Meeting") {
                        setActiveTab("Upload")
                      }

                      if (card.title === "Analytics") {
                        setActiveTab("Analytics")
                      }

                      if (card.title === "AI Insights") {
                        setActiveTab("AI Insights")
                      }

                      if (card.title === "Meeting History") {
                        setActiveTab("History")
                      }
                    }}

                    whileHover={{
                      scale: 1.05,
                      y: -10
                    }}

                    transition={{
                      type: "spring",
                      stiffness: 250
                    }}

                    className={`
                      relative
                      overflow-hidden
                      rounded-3xl
                      border
                      ${card.border}
                      bg-white/5
                      backdrop-blur-xl
                      p-8
                      cursor-pointer
                      shadow-2xl
                      group
                    `}
                  >

                    {/* Glow */}

                    <div className={`
                      absolute
                      inset-0
                      opacity-0
                      group-hover:opacity-100
                      transition
                      duration-700
                      bg-gradient-to-br
                      ${card.color}
                    `} />

                    {/* Content */}

                    <div className="relative z-10">

                      <div className="text-5xl mb-6">

                        {card.icon}

                      </div>

                      <h2 className="text-2xl font-bold mb-4">

                        {card.title}

                      </h2>

                      <p className="leading-8 text-gray-300">

                        {card.desc}

                      </p>

                    </div>

                  </motion.div>
                ))}

              </div>

            </div>
          )}

          {/* UPLOAD */}

          {activeTab === "Upload" && (

            <div className="max-w-4xl">

              <h1 className="text-5xl font-black mb-6">

                Upload Meeting

              </h1>

              <p className="text-gray-400 text-xl mb-12">

                Upload mp3 or wav files for AI-powered analysis.

              </p>

              <div className="
                rounded-3xl
                border
                border-white/10
                bg-white/5
                backdrop-blur-xl
                p-10
              ">

                <input
                  type="file"
                  accept=".mp3,.wav"
                  onChange={(e) => {

                    if (e.target.files?.[0]) {

                      setFile(e.target.files[0])
                    }
                  }}
                  className="mb-8"
                />

                <br />

                <motion.button

                  whileHover={{
                    scale: 1.05
                  }}

                  whileTap={{
                    scale: 0.95
                  }}

                  onClick={handleUpload}

                  disabled={loading}

                  className="
                    rounded-2xl
                    bg-gradient-to-r
                    from-fuchsia-500
                    to-cyan-500
                    px-8
                    py-4
                    text-lg
                    font-bold
                    shadow-[0_0_35px_rgba(168,85,247,0.5)]
                  "
                >

                  {loading
                    ? "Analyzing..."
                    : "Analyze Meeting"}

                </motion.button>

              </div>

            </div>
          )}

          {/* ANALYTICS */}

          {activeTab === "Analytics" && result && (

            <div className="grid grid-cols-1 xl:grid-cols-2 gap-10">

              {/* Health */}

              <div className="
                rounded-3xl
                border
                border-white/10
                bg-white/5
                backdrop-blur-xl
                p-8
              ">

                <h2 className="text-4xl font-black mb-8">

                  Meeting Health

                </h2>

                <div className="mb-8">

                  <div className="flex justify-between mb-3">

                    <span className="text-lg">

                      Health Score

                    </span>

                    <span className="text-green-400 font-bold text-2xl">

                      {result.analysis.meeting_health}

                    </span>

                  </div>

                  <div className="w-full h-5 bg-zinc-700 rounded-full overflow-hidden">

                    <motion.div
                      initial={{ width: 0 }}

                      animate={{
                        width: `${result.analysis.meeting_health}%`
                      }}

                      transition={{
                        duration: 1
                      }}

                      className="
                        h-5
                        rounded-full
                        bg-gradient-to-r
                        from-red-500
                        via-yellow-400
                        to-green-400
                      "
                    />

                  </div>

                </div>

                <div className="grid grid-cols-2 gap-6">

                  <div className="
                    rounded-2xl
                    bg-black/40
                    border
                    border-white/10
                    p-6
                  ">

                    <p className="text-gray-400 mb-2">

                      Risk Level

                    </p>

                    <p className="text-2xl font-bold capitalize text-yellow-400">

                      {result.analysis.risk_level}

                    </p>

                  </div>

                  <div className="
                    rounded-2xl
                    bg-black/40
                    border
                    border-white/10
                    p-6
                  ">

                    <p className="text-gray-400 mb-2">

                      Dominant Emotion

                    </p>

                    <p className="text-2xl font-bold capitalize text-fuchsia-400">

                      {result.analysis.dominant_emotion}

                    </p>

                  </div>

                </div>

              </div>

              {/* Chart */}

              <div className="
                rounded-3xl
                border
                border-white/10
                bg-white/5
                backdrop-blur-xl
                p-8
              ">

                <h2 className="text-4xl font-black mb-8">

                  Sentiment Distribution

                </h2>

                <div className="h-[400px]">

                  <ResponsiveContainer width="100%" height="100%">

                    <PieChart>

                      <Pie
                        data={chartData}
                        cx="50%"
                        cy="50%"
                        innerRadius={90}
                        outerRadius={140}
                        paddingAngle={5}
                        dataKey="value"

                        label={({ name, percent, value }) => {

                          if (value === 0) return ""

                          return `${name} ${(percent * 100).toFixed(0)}%`
                        }}
                      >

                        {chartData.map((entry, index) => (

                          <Cell
                            key={index}
                            fill={COLORS[index]}
                          />

                        ))}

                      </Pie>

                      <Tooltip />

                    </PieChart>

                  </ResponsiveContainer>

                </div>

              </div>

            </div>
          )}

        </section>

      </div>

    </main>
  )
}
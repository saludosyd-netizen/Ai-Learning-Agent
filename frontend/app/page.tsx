'use client'

import { useState } from 'react'

export default function Home() {
  const [file, setFile] = useState<File | null>(null)
  const [result, setResult] = useState('')

  const upload = async () => {
    if (!file) return

    const formData = new FormData()
    formData.append('file', file)

    const res = await fetch('http://localhost:8000/upload', {
      method: 'POST',
      body: formData
    })

    const data = await res.json()
    setResult(JSON.stringify(data, null, 2))
  }

  return (
    <div className="p-10">
      <h1 className="text-3xl font-bold mb-6">
        AI Learning Agent
      </h1>

      <input
        type="file"
        onChange={(e) => {
          if (e.target.files) {
            setFile(e.target.files[0])
          }
        }}
      />

      <button
        onClick={upload}
        className="bg-black text-white px-4 py-2 mt-4 rounded"
      >
        上传文件
      </button>

      <pre className="mt-6 bg-gray-100 p-4 rounded">
        {result}
      </pre>
    </div>
  )
}
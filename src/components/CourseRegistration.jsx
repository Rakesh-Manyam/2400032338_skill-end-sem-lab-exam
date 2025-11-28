import React, { useState } from 'react'

export default function CourseRegistration() {
  const [courses, setCourses] = useState([
    { id: 1, code: 'CS101', title: 'Intro to Computer Science' },
    { id: 2, code: 'MATH201', title: 'Calculus II' },
  ])
  const [selected, setSelected] = useState('')

  function addCourse() {
    if (!selected) return
    setCourses(prev => [...prev, { id: Date.now(), code: selected, title: selected }])
    setSelected('')
  }

  return (
    <section className="course-registration">
      <h2>Course Registration</h2>
      <div>
        <select value={selected} onChange={e => setSelected(e.target.value)}>
          <option value="">-- select course code --</option>
          <option value="CS101">CS101 - Intro to Computer Science</option>
          <option value="MATH201">MATH201 - Calculus II</option>
          <option value="ENG301">ENG301 - Advanced Writing</option>
        </select>
        <button onClick={addCourse}>Add</button>
      </div>
      <ul>
        {courses.map(c => (
          <li key={c.id}>{c.code} — {c.title}</li>
        ))}
      </ul>
    </section>
  )
}

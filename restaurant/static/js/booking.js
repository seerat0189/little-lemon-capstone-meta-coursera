const form = document.getElementById("booking-form")
const dateInput = document.getElementById("date")
const bookingsDiv = document.getElementById("bookings")

function loadBookings(){

fetch(`/bookings/?date=${dateInput.value}`)

.then(response => response.json())

.then(data => {

bookingsDiv.innerHTML = ""

if(data.length === 0){
bookingsDiv.innerHTML = "No Booking"
return
}

data.forEach(b => {

const p = document.createElement("p")

p.innerText = `${b.first_name} - ${b.reservation_slot}:00`

bookingsDiv.appendChild(p)

})

})

}

dateInput.addEventListener("change", loadBookings)

loadBookings()


form.addEventListener("submit", function(e){

e.preventDefault()

fetch("/bookings/", {

method: "POST",

headers:{
"Content-Type":"application/json"
},

body: JSON.stringify({
first_name: document.getElementById("name").value,
reservation_date: document.getElementById("date").value,
reservation_slot: document.getElementById("slot").value
})

})

.then(response => {

if(response.status === 400){
alert("Slot already booked")
return
}

return response.json()

})

.then(data => {

loadBookings()

})

})
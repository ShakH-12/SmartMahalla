const register = (username, password, password2) => {
    fetch(burl + "/api/user/", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username: username, password: password, password2: password2})
    })
        .then(res => res.json())
        .then(data => {
            console.log("register: ", data)
            if (!data.id) {
                if (data.username) { alert(data.username) }
                if (data.password) { alert(data.password) }
                if (data.password2) { alert(data.password2) }
                if (data.detail) { alert(data.detail) }
            } else {
                login(username, password)
            }
        })
}

const login = (username, password) => {
    fetch(burl + "/api/token/", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username: username, password: password})
    })
        .then(res => res.json())
        .then(data => {
            console.log("login: ", data)
            localStorage.setItem("access", data.access)
            localStorage.setItem("refresh", data.refresh)
            history.back()
        })
}
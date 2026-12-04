const form=document.getElementById('getdata');
const resultP  = document.getElementById("result");
const tasksBtn = document.getElementById("loadTasks");
const tasksPre = document.getElementById("tasks"); 
let accessToken  = null;
let refreshToken = null;
form.addEventListener('submit',async function(e)
{
    e.preventDefault();
    const name=document.getElementById('name').value.trim()
    const password=document.getElementById('password').value.trim()
    if (!name || !password)
    {
        alert("Please enter valid name and password");return;
    }
    try
    {    
        const response=await fetch(`/${encodeURIComponent(name)}/${encodeURIComponent(password)}`,
            {
                method:"POST",
                headers:{"Content-Type":"application/json"},
                body:JSON.stringify({name:name,password:password})
            });
        const result=await response.json();
        if (!response.ok)
        {
            resultP.textContent=result.message;
            return ;
        }
        accessToken  = result.access_token;
        refreshToken = result.refresh_token;
        const paragraph=document.getElementById("result");
        tasksBtn.style.display = "inline-block";
        resultP.textContent = result.message;
        paragraph.textContent=result.message;

    }
    catch(error)
    {
        alert(`Error! ${error}`)
    }
    
})
tasksBtn.addEventListener("click", async () => {
  if (!accessToken) {
    alert("Please log in first");
    return;}

    try {
        const res = await fetch("/tasks", {
        method: "GET",
        headers: { Authorization: `Bearer ${accessToken}` },
        });

        if (res.status === 401) {
        const refreshed = await tryRefresh();
        if (refreshed) return tasksBtn.click();
        alert("Session expired — please log in again");
        return;
        }

        const data = await res.json();
        tasksPre.textContent = JSON.stringify(data, null, 2);
    } catch (err) {
        alert(`Error! ${err}`);
    }
    });
async function tryRefresh() {
    if (!refreshToken) return false;
    const res = await fetch("/refresh", {
        method: "POST",
        headers: { Authorization: `Bearer ${refreshToken}` },
    });
    if (!res.ok) return false;
    const data = await res.json();
    accessToken = data.access_token;
    return true;
    };

const { Builder, By, until } = require("selenium-webdriver");

async function testInvalidLogin() {
    const driver = await new Builder()
        .forBrowser("chrome")
        .build();

    try {
        await driver.get("http://127.0.0.1:5000/login");
        await driver.sleep(3000);

        await driver.findElement(By.name("email"))
            .sendKeys("wrong@example.com");
       

        await driver.findElement(By.name("password"))
            .sendKeys("wrongpassword");
        await driver.sleep(3000);

        await driver.findElement(By.css("button[type='submit'], button"))
            .click();
       

        await driver.wait(
            until.urlContains("/login"),
            3000
        );

        const pageText = await driver.findElement(By.tagName("body")).getText();

        if (pageText.includes("Invalid email or password.")) {
            console.log("Invalid login test: PASSED");
        } else {
            console.log("Invalid login test: FAILED");
        }

    } catch (error) {
        console.log("Invalid login test: FAILED");
        console.log(error.message);

    } finally {
        await driver.sleep(3000);
        await driver.quit();
    }
}

testInvalidLogin();

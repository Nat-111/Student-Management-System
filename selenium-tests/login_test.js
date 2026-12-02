
const { Builder, By, until } = require("selenium-webdriver");

async function testLoginPage() {
    const driver = await new Builder()
        .forBrowser("chrome")
        .build();

    try {
        await driver.get("http://127.0.0.1:5000/login");

        await driver.wait(
            until.elementLocated(By.name("email")),
            5000
        );

        console.log("Login page test: PASSED");

        // Keep browser open for 10 seconds
        await driver.sleep(10000);

    } catch (error) {
        console.log("Login page test: FAILED");
        console.log(error.message);

    } finally {
        await driver.quit();
    }
}

testLoginPage();

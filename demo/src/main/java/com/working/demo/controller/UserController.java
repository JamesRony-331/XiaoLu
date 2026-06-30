package com.working.demo.controller;

import com.working.demo.entity.dto.user.UserLoginDTO;
import com.working.demo.entity.dto.user.UserRegisterDTO;
import com.working.demo.entity.vo.ResponseVO;
import com.working.demo.service.UserService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import jakarta.annotation.Resource;
@RestController
@RequestMapping("/user")
public class UserController extends ABaseController{

    @Resource
    private UserService userService;

    @PostMapping("/login")
    public ResponseVO login(@Valid @RequestBody UserLoginDTO loginDTO) {
        return getSuccessResponseVO(userService.login(loginDTO));
    }

    @PostMapping("/register")
    public ResponseVO register(@Valid @RequestBody UserRegisterDTO registerDTO) {
        return getSuccessResponseVO(userService.register(registerDTO));
    }
}
